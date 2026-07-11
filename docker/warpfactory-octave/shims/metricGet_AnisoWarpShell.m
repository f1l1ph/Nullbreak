function [Metric,diag] = metricGet_AnisoWarpShell(gridSize,worldCenter,m,R1,R2,Rbuff,sigma,smoothFactor,vWarp,gridScaling,Gamma,lambda,Nfine)
%% METRICGET_ANISOWARPSHELL  Pressure-anisotropic polytropic TOV warp shell.
% metricGet_PolyWarpShell + Bowers-Liang-style proportional anisotropy:
%   P_t = P_r * (1 + lambda)
% The radial pressure equation gains the conservation-law anisotropy term
% (SI units, matching this file's convention: P in Pa, rho in kg/m^3):
%   dP_r/dr = -G/r^2 (rho + P_r/c^2)(M + 4 pi r^3 P_r/c^2)/(1 - 2GM/(r c^2))
%             + 2 (P_t - P_r)/r
% and with P_t = (1+lambda) P_r the extra term is 2*lambda*P_r/r — EXACTLY
% zero at lambda = 0, so the lambda = 0 path is algebraically identical to
% metricGet_PolyWarpShell (bit-for-bit; verified by the container test).
%
% The metric downstream needs no other change: dM/dr = 4 pi r^2 rho and the
% lapse equation depend only on M and the RADIAL pressure, so feeding the
% anisotropic-TOV M(r), P_r(r) into the identical assembly yields a metric
% whose Einstein tensor carries T^theta_theta = P_t self-consistently.
%
% INPUTS mirror metricGet_PolyWarpShell, plus:
%   lambda - anisotropy ratio, P_t = P_r*(1+lambda). 0 = isotropic (poly).
%   Nfine  - radial samples for the TOV structure solve (default 400).
% doWarp is implicit (=1): a compact-sigmoid warp shift is always added.
%
% Extra diagnostics: diag.lambda, diag.max_Pt_over_rhoc2 (source-fluid DEC
% check on the tangential stress; > 1 means the FLUID itself violates DEC),
% diag.max_Pr_over_rhoc2 (radial counterpart).

  if nargin < 13 || isempty(Nfine), Nfine = 400; end
  Gc = G(); cc = c();

  Metric.type = "metric"; Metric.name = "Aniso Warp Shell";
  Metric.scaling = gridScaling; Metric.coords = "cartesian";
  Metric.index = "covariant"; Metric.date = date;

  worldSize = sqrt((gridSize(2)*gridScaling(2)-worldCenter(2))^2 + ...
                   (gridSize(3)*gridScaling(3)-worldCenter(3))^2 + ...
                   (gridSize(4)*gridScaling(4)-worldCenter(4))^2);
  rSampleRes = 10^5;
  rsample = linspace(0, worldSize*1.2, rSampleRes);

  % ---- anisotropic polytropic structure ----
  [rf,rho_prof,P_prof,rho1,K,cs2,rsurf,massout] = ...
      solveStruct(m,R1,R2,Gamma,lambda,Nfine,Gc,cc);
  rho = zeros(1,numel(rsample)); P = zeros(1,numel(rsample));
  mask = (rsample>=R1 & rsample<=R2);
  rho(mask) = interp1(rf,rho_prof,rsample(mask),'linear',0);
  P(mask)   = interp1(rf,P_prof,  rsample(mask),'linear',0);
  Metric.params.rho = rho; Metric.params.P = P;
  Metric.params.Pt = (1+lambda)*P;   % tangential pressure (diagnostic only)

  % ---- downstream identical to metricGet_PolyWarpShell ----
  [~, maxR] = min(diff(rho>0)); maxR = rsample(maxR);
  rho = smooth(smooth(smooth(smooth(rho,1.79*smoothFactor),1.79*smoothFactor),1.79*smoothFactor),1.79*smoothFactor)';
  Metric.params.rhosmooth = rho;
  P = smooth(smooth(smooth(smooth(P,smoothFactor),smoothFactor),smoothFactor),smoothFactor)';
  Metric.params.Psmooth = P;
  M = cumtrapz(rsample, 4*pi.*rho.*rsample.^2); M(M<0) = max(M);
  Metric.params.M = M; Metric.params.rVec = rsample;

  shiftRadialVector = compactSigmoid(rsample,R1,R2,sigma,Rbuff);
  shiftRadialVector = smooth(smooth(shiftRadialVector,smoothFactor),smoothFactor);

  B = (1-2*Gc.*M./rsample/cc^2).^(-1); B(1) = 1;
  a = alphaNumericSolver(M,P,maxR,rsample);
  A = -exp(2.*a);
  Metric.params.A = A; Metric.params.B = B;

  Metric.tensor = cell(4);
  for mu=1:4, for nu=1:4, Metric.tensor{mu,nu} = zeros(gridSize); end, end
  ShiftMatrix = zeros(gridSize); epsilon = 0;
  for i=1:gridSize(2), for j=1:gridSize(3), for k=1:gridSize(4)
    x = i*gridScaling(2)-worldCenter(2);
    y = j*gridScaling(3)-worldCenter(3);
    z = k*gridScaling(4)-worldCenter(4);
    r = sqrt(x^2+y^2+z^2)+epsilon;
    theta = atan2(sqrt(x^2+y^2),z); phi = atan2(y,x);
    [~, minIdx] = min(abs(rsample-r));
    if rsample(minIdx) > r, minIdx = minIdx-1; end
    minIdx = minIdx + (r-rsample(minIdx))/(rsample(minIdx+1)-rsample(minIdx));
    g11_sph = legendreRadialInterp(A,minIdx);
    g22_sph = legendreRadialInterp(B,minIdx);
    [g11,g22c,g23,g24,g33,g34,g44] = sph2cartDiag(theta,phi,g11_sph,g22_sph);
    Metric.tensor{1,1}(1,i,j,k)=g11; Metric.tensor{2,2}(1,i,j,k)=g22c;
    Metric.tensor{2,3}(1,i,j,k)=g23; Metric.tensor{3,2}(1,i,j,k)=g23;
    Metric.tensor{2,4}(1,i,j,k)=g24; Metric.tensor{4,2}(1,i,j,k)=g24;
    Metric.tensor{3,3}(1,i,j,k)=g33; Metric.tensor{3,4}(1,i,j,k)=g34;
    Metric.tensor{4,3}(1,i,j,k)=g34; Metric.tensor{4,4}(1,i,j,k)=g44;
    ShiftMatrix(1,i,j,k) = legendreRadialInterp(shiftRadialVector,minIdx);
  end, end, end
  Metric.tensor{1,2} = Metric.tensor{1,2}-Metric.tensor{1,2}.*ShiftMatrix - ShiftMatrix*vWarp;
  Metric.tensor{2,1} = Metric.tensor{1,2};

  diag.rho1=rho1; diag.K=K; diag.cs2=cs2; diag.rsurf=rsurf;
  diag.massout=massout; diag.horizon=max(2*Gc.*M./rsample/cc^2);
  diag.lambda=lambda;
  idx = rho_prof > 0;
  if any(idx)
    diag.max_Pr_over_rhoc2 = max(P_prof(idx)./(rho_prof(idx)*cc^2));
    diag.max_Pt_over_rhoc2 = (1+lambda)*diag.max_Pr_over_rhoc2;
  else
    diag.max_Pr_over_rhoc2 = 0; diag.max_Pt_over_rhoc2 = 0;
  end
end

% ============ anisotropic polytropic TOV structure solver ==================
% Identical to metricGet_PolyWarpShell's solver with lambda threaded through;
% the ONLY physics change is the +2*lambda*P/r term in the four RK4 stage
% derivatives inside integ() (exactly zero at lambda = 0).
function [rf,rho_prof,P_prof,rho1,K,cs2,rsurf,massout]=solveStruct(Mtarget,R1,R2,Gamma,lambda,Nfine,Gc,cc)
  vol=4/3*pi*(R2^3-R1^3); rho0=Mtarget/vol;
  P1g=4/3*pi*Gc*rho0^2*((R2^2-R1^2)/2+R1^3*(1/R2-1/R1)); Kgref=P1g/rho0^Gamma;
  fm=@(lr) massOf(exp(lr),Gamma,lambda,R1,R2,Nfine,Kgref,rho0,Mtarget,Gc,cc)-Mtarget;
  lo=log(rho0*0.8); hi=log(rho0*1.5); flo=fm(lo); fhi=fm(hi); it=0;
  while flo*fhi>0 && it<30
    if abs(flo)<abs(fhi), lo=lo-0.8; flo=fm(lo); else hi=hi+0.8; fhi=fm(hi); end
    it=it+1;
  end
  rho1=exp(fzero(fm,[lo hi]));
  Kg=Kgref*(rho1/rho0)^(2-Gamma);
  K=findK(rho1,Gamma,lambda,R1,R2,Nfine,Kg,Gc,cc);
  [Pf,Mf,rsurf]=integ(rho1,K,Gamma,lambda,R1,R2,Nfine,Gc,cc);
  rf=linspace(R1,R2,Nfine); rho_prof=(max(Pf,0)/K).^(1/Gamma); P_prof=Pf;
  cs2=Gamma*K*max(rho_prof)^(Gamma-1)/cc^2; massout=Mf(end);
end
function m=massOf(rho1,Gamma,lambda,R1,R2,Nfine,Kgref,rho0,Mtarget,Gc,cc)
  try
    Kg=Kgref*(rho1/rho0)^(2-Gamma);
    K=findK(rho1,Gamma,lambda,R1,R2,Nfine,Kg,Gc,cc);
    [~,Mf,~]=integ(rho1,K,Gamma,lambda,R1,R2,Nfine,Gc,cc); m=Mf(end);
    if ~isfinite(m) || m<=0, m=10*Mtarget*(rho1/rho0); end
  catch
    m=10*Mtarget*(rho1/rho0);
  end
end
function K=findK(rho1,Gamma,lambda,R1,R2,Nfine,Kg,Gc,cc)
  f=@(lk) rsOf(rho1,exp(lk),Gamma,lambda,R1,R2,Nfine,Gc,cc)-R2;
  l0=log(Kg); lo=l0; hi=l0; got=false;
  if f(l0)<0
    for s=0.7:0.7:50, hi=l0+s; if f(hi)>=0, got=true; break; end, end, lo=l0;
  else
    for s=0.7:0.7:50, lo=l0-s; if f(lo)<0, got=true; break; end, end, hi=l0;
  end
  if ~got
    grid=l0+(-50:0.6:50); prev=f(grid(1));
    for gi=2:numel(grid), cur=f(grid(gi)); if prev*cur<0, lo=grid(gi-1); hi=grid(gi); got=true; break; end, prev=cur; end
  end
  if ~got, error('findK: no bracket rho1=%.3e G=%.3f lam=%.3f',rho1,Gamma,lambda); end
  K=exp(fzero(f,[lo hi]));
end
function rs=rsOf(rho1,K,Gamma,lambda,R1,R2,Nfine,Gc,cc), [~,~,rs]=integ(rho1,K,Gamma,lambda,R1,R2,Nfine,Gc,cc); end
function [Pf,Mf,rsurf]=integ(rho1,K,Gamma,lambda,R1,R2,Nfine,Gc,cc)
  c2=cc*cc; ig=1/Gamma; rf=linspace(R1,R2,Nfine); dr=rf(2)-rf(1);
  P=K*rho1^Gamma; M=0; Pf=zeros(1,Nfine); Mf=zeros(1,Nfine); Pf(1)=P;
  rsurf=R2; crossed=false;
  for ii=2:Nfine
    r=rf(ii-1);
    Pp=max(P,0); rho=(Pp>0)*(Pp/K)^ig; d=1-2*Gc*M/(r*c2);
    a1=-Gc/(r*r)*(rho+P/c2)*(M+4*pi*r^3*P/c2)/d + 2*lambda*Pp/r; b1=4*pi*r*r*rho;
    r2=r+dr/2; P2=P+dr/2*a1; M2=M+dr/2*b1;
    Pp=max(P2,0); rho=(Pp>0)*(Pp/K)^ig; d=1-2*Gc*M2/(r2*c2);
    a2=-Gc/(r2*r2)*(rho+P2/c2)*(M2+4*pi*r2^3*P2/c2)/d + 2*lambda*Pp/r2; b2=4*pi*r2*r2*rho;
    P3=P+dr/2*a2; M3=M+dr/2*b2;
    Pp=max(P3,0); rho=(Pp>0)*(Pp/K)^ig; d=1-2*Gc*M3/(r2*c2);
    a3=-Gc/(r2*r2)*(rho+P3/c2)*(M3+4*pi*r2^3*P3/c2)/d + 2*lambda*Pp/r2; b3=4*pi*r2*r2*rho;
    r4=r+dr; P4=P+dr*a3; M4=M+dr*b3;
    Pp=max(P4,0); rho=(Pp>0)*(Pp/K)^ig; d=1-2*Gc*M4/(r4*c2);
    a4=-Gc/(r4*r4)*(rho+P4/c2)*(M4+4*pi*r4^3*P4/c2)/d + 2*lambda*Pp/r4; b4=4*pi*r4*r4*rho;
    Pn=P+dr/6*(a1+2*a2+2*a3+a4); Mn=M+dr/6*(b1+2*b2+2*b3+b4);
    if ~crossed && Pn<=0, rsurf=rf(ii-1)+P/(P-Pn)*dr; crossed=true; end
    P=max(Pn,0); M=Mn; Pf(ii)=P; Mf(ii)=M;
  end
  if ~crossed
    dPe=(Pf(end)-Pf(end-1))/dr;
    if dPe<0, rsurf=R2+Pf(end)/(-dPe); else rsurf=R2+(R2-R1); end
  end
end
