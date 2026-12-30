import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! Moving intervals in the joint count. The projected coordinates are
chosen in the hand proof. The lower end of an integer interval can be the
ceiling of a real number depending on the entire intended price. -/

namespace MovingIntervals

def slot {s : ℕ} (x l : ℤ) (hx : l ≤ x ∧ x < l + (s : ℤ)) : Fin s :=
  ⟨(x-l).toNat, by omega⟩

theorem slot_unique {s : ℕ} {l x y : ℤ}
    {hx : l ≤ x ∧ x < l + (s : ℤ)} {hy : l ≤ y ∧ y < l + (s : ℤ)}
    (eq : slot x l hx = slot y l hy) : x = y := by
  have hv := congrArg Fin.val eq
  change (x-l).toNat = (y-l).toNat at hv
  omega

/-- The second block may shift by a different amount at each projected input.
    First recover that input, then recover the point on its fiber. -/
theorem block_capacity {s j k : ℕ} {Point Input : Type*} [Fintype Point]
    (u : Point → Input) (x : Input → Fin j → ℤ) (q : Point → Fin k → ℤ)
    (lo : Fin j → ℤ) (base : Input → Fin k → ℤ)
    (hx : ∀ a i, lo i ≤ x (u a) i ∧ x (u a) i < lo i + (s : ℤ))
    (hq : ∀ a i, base (u a) i ≤ q a i ∧ q a i < base (u a) i + (s : ℤ))
    (projection : ∀ a b, x (u a) = x (u b) → u a = u b)
    (fiber : ∀ a b, u a = u b → q a = q b → a = b) :
    Fintype.card Point ≤ s ^ (j+k) := by
  let code : Point → (Fin j → Fin s) × (Fin k → Fin s) := fun a =>
    (fun i => slot _ _ (hx a i), fun i => slot _ _ (hq a i))
  have hinj : Function.Injective code := by
    intro a b he
    have hu : u a = u b := by
      apply projection
      funext i
      exact slot_unique (hx := hx a i) (hy := hx b i) (congrFun (congrArg Prod.fst he) i)
    apply fiber a b hu
    funext i
    have h := congrArg Fin.val (congrFun (congrArg Prod.snd he) i)
    change (q a i - base (u a) i).toNat = (q b i - base (u b) i).toNat at h
    rw [hu] at h
    have ha := hq a i
    rw [hu] at ha
    have hb := hq b i
    omega
  simpa only [Fintype.card_prod, Fintype.card_fun, Fintype.card_fin, pow_add] using
    Fintype.card_le_of_injective code hinj

/-- The convex addition is evaluated at the actual integer price.
    Only the displayed support needs a bound for moving the price. -/
theorem midpoint_budget {a b c : ℝ} {scale err move decode : ℝ}
    (scale_pos : 0 < scale)
    (small : err + move + decode < scale / 2)
    (graph : |a| ≤ err) (tube : |b| ≤ move) (hull : |c| ≤ decode) :
    |a+b+c| / (2*scale) < 1/4 := by
  apply (div_lt_iff₀ (by linarith : 0 < 2*scale)).mpr
  linarith [abs_add_le a b, abs_add_le (a+b) c]

#print axioms slot_unique
#print axioms block_capacity
#print axioms midpoint_budget

end MovingIntervals
