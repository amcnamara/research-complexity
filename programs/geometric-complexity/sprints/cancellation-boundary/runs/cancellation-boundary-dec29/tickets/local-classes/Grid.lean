import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Pi
import Mathlib.Tactic.Linarith

/- Finite-price descent for the doubled matching paths. -/
namespace BranchGrid

/-- Two different words cannot both miss all large axes at one edge
    where the first-connector coefficient attains the visible norm. -/
theorem unique {I : Type} (u v : I → Bool) (a : ℝ) (s : I → Bool → ℝ)
    (paired : ∀ i, |a + s i (u i)| < |a| / 2)
    (disabled : ∀ i, |s i (!(v i))| < |a| / 2) : u = v := by
  funext i
  by_contra ne
  have alt : u i = !(v i) := by
    cases h : u i <;> cases h' : v i <;> simp_all
  have h := disabled i
  rw [← alt] at h
  have t := abs_sub (a + s i (u i)) (s i (u i))
  rw [add_sub_cancel_right] at t
  linarith only [paired i, h, t]

/-- If all the grid points were bad, record one failed comparison per point
    and use its free axis to encode an arbitrary extra letter. -/
theorem avoid {I J A : Type} [Fintype I] [Fintype J] [Fintype A] [Nonempty A]
    (axis : J → I) (bad : J → (I → A) → Prop)
    (thin : ∀ j x y, bad j x → bad j y → (∀ i, i ≠ axis j → x i = y i) → x = y)
    (size : Fintype.card J < Fintype.card A) :
    ∃ x, ∀ j, ¬ bad j x := by
  classical
  by_contra! all
  choose g hg using all
  let f : (I → A) × A → J × (I → A) := fun (x,a) =>
    (g x, Function.update x (axis (g x)) a)
  have inj : Function.Injective f := by
    rintro ⟨x,a⟩ ⟨y,b⟩ h
    have he : g x = g y := congrArg Prod.fst h
    have eq : Function.update x (axis (g x)) a =
        Function.update y (axis (g y)) b := congrArg Prod.snd h
    rw [← he] at eq
    have xy : x = y := by
      refine thin (g x) x y (hg x) (he.symm ▸ hg y) ?_
      intro i hi
      simpa [Function.update_of_ne hi] using congrFun eq i
    have ab : a = b := by simpa using congrFun eq (axis (g x))
    exact Prod.ext xy ab
  have hc := Fintype.card_le_of_injective f inj
  rw [Fintype.card_prod, Fintype.card_prod, Nat.mul_comm _ (Fintype.card A)] at hc
  exact (not_lt_of_ge hc) (Nat.mul_lt_mul_of_pos_right size Fintype.card_pos)

/-- On a chosen axis, a comparison cannot be close to a tie twice.
    The radius here includes all variations of the smaller score. -/
theorem spread (a b x y R : ℝ) (gap : 2 * R < |a|) (sep : 1 ≤ y-x)
    (hx : |a*x+b| ≤ R) (hy : |a*y+b| ≤ R) : False := by
  have h := (abs_sub (a*y+b) (a*x+b)).trans (add_le_add hy hx)
  rw [add_sub_add_right_eq_sub, ← mul_sub, abs_mul,
      abs_of_pos (lt_of_lt_of_le zero_lt_one sep)] at h
  linarith only [h, gap, le_mul_of_one_le_right (abs_nonneg a) sep]

/-- The affine piece active at the central score attains each scalar
    perturbation slope up to twice the unit error, after scaling. -/
theorem contact (T y p c : ℝ) (h : 0 < T) (base : -1 ≤ c)
    (plus : c + T*y ≤ T*p + 1) (minus : c - T*y ≤ -(T*p) + 1) :
    |y - p| ≤ 2 / T := by
  apply (le_div_iff₀ h).mpr
  rw [← abs_of_pos h, ← abs_mul, abs_le]
  constructor <;> linarith

#print axioms unique
#print axioms avoid
#print axioms spread
#print axioms contact
end BranchGrid
