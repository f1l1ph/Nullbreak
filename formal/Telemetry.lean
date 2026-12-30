import Std

/- Offline telemetry replay model. Ticks are unbounded and comparable within
   a recording epoch. The reader supplies the epoch and acquisition times.
   A true result says nothing about measurement accuracy or crew safety. -/
namespace Nullbreak.Telemetry

structure Stamp where
  epoch : Nat
  tick : Nat

def fresh (now : Stamp) (limit : Nat) (s : Stamp) : Bool :=
  decide (s.epoch = now.epoch ∧ s.tick ≤ now.tick ∧ now.tick - s.tick ≤ limit)

def eligible (now : Stamp) (limit : Nat) (a b : Option Stamp) : Bool :=
  match a, b with
  | some x, some y => fresh now limit x && fresh now limit y
  | _, _ => false

/-- A pair accepted for comparison has bounded skew in both directions. -/
theorem boundedSkew {now x y : Stamp} {limit : Nat}
    (h : eligible now limit (some x) (some y) = true) :
    x.epoch = y.epoch ∧ x.tick ≤ y.tick + limit ∧ y.tick ≤ x.tick + limit := by
  simp [eligible, fresh] at h
  omega

/-- Advancing the clock cannot make an expired sample usable again,
    even if the other channel has been replaced. -/
theorem expiredStaysRejected {now later x : Stamp} {limit : Nat}
    (other : Option Stamp) (expired : x.tick + limit < now.tick)
    (advance : now.tick ≤ later.tick) :
    eligible later limit (some x) other = false := by
  have hx : fresh later limit x = false := by
    simp [fresh]
    omega
  cases other <;> simp [eligible, hx]

-- Nat subtraction saturates at zero. An age-only check accepts a future tick.
#guard (10 : Nat) - 11 ≤ 2
#guard !fresh ⟨1,10⟩ 2 ⟨1,11⟩
#guard eligible ⟨1,10⟩ 2 (some ⟨1,8⟩) (some ⟨1,10⟩)
#guard !eligible ⟨1,11⟩ 2 (some ⟨1,8⟩) (some ⟨1,10⟩)
#guard !eligible ⟨2,10⟩ 2 (some ⟨1,10⟩) (some ⟨2,10⟩)
#guard !eligible ⟨1,10⟩ 2 (some ⟨1,9⟩) none
#guard !eligible ⟨1,10⟩ 2 none (some ⟨1,9⟩)

#print axioms boundedSkew
#print axioms expiredStaysRejected
end Nullbreak.Telemetry
