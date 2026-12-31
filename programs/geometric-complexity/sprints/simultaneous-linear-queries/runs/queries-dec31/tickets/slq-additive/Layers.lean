import Mathlib.Algebra.MonoidAlgebra.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

/-! An elementary, dyadic case of the concentration step of Ferber–Jain–Zhao.
Mass functions count outcomes (unnormalized) in any additive abelian group.
This uses neither a restriction on the ambient dimension nor a finite field. -/

namespace AdditiveQueries

open Finset

variable {G : Type*} [AddCommGroup G]

abbrev Counts (G : Type*) := AddMonoidAlgebra ℕ G

noncomputable def diff (f : Counts G) : Counts G :=
  f * AddMonoidAlgebra.domCongr ℕ ℕ (AddEquiv.neg G) f

private theorem diff_mul (f g : Counts G) : diff (f * g) = diff f * diff g := by
  simp only [diff, map_mul]
  exact mul_mul_mul_comm _ _ _ _

private theorem atSum (f g : Counts G) (x : G) :
    (f * g) x = ∑ y ∈ f.support, f y * g (-y + x) :=
  @MonoidAlgebra.mul_apply_left ℕ (Multiplicative G) _ _ f g x

private theorem atZero (f : Counts G) :
    diff f 0 = ∑ y ∈ f.support, (f y)^2 := by
  rw [diff, atSum]
  apply sum_congr rfl
  intro y _
  change f y * f (-(-y + 0)) = _
  simp [pow_two]

theorem atomStep (f g : Counts G) (x : G) :
    ((f * g) x)^2 ≤ diff f 0 * diff g 0 := by
  classical
  rw [atSum, atZero, atZero]
  refine (sum_mul_sq_le_sq_mul_sq f.support f (fun y => g (-y+x))).trans ?_
  apply Nat.mul_le_mul_left
  have hi : Function.Injective (fun y : G => -y+x) :=
    fun _ _ h => neg_injective (add_right_cancel h)
  rw [← sum_image (f := fun y : G => (g y)^2) hi.injOn]
  let s := f.support.image (fun y : G => -y+x)
  calc
    _ ≤ ∑ y ∈ g.support ∪ s, (g y)^2 :=
      sum_le_sum_of_subset (subset_union_right)
    _ = _ := by
      symm
      apply sum_subset subset_union_left
      intro y _ hy
      simpa [Finsupp.mem_support_iff] using hy

/-- A full tree has 2^h layers. Each leaf holds one distribution of layer sums. -/
inductive Layers (G : Type*) : ℕ → Type _
  | leaf : Counts G → Layers G 0
  | fork {h : ℕ} : Layers G h → Layers G h → Layers G (h+1)

namespace Layers

noncomputable def total : {h : ℕ} → Layers G h → Counts G
  | _, leaf f => f
  | _, fork a b => total a * total b

noncomputable def reflected : {h : ℕ} → Layers G h → Layers G h
  | _, leaf f => leaf (diff f)
  | _, fork a b => fork (reflected a) (reflected b)

def multiply (v : Counts G → ℕ) : {h : ℕ} → Layers G h → ℕ
  | _, leaf f => v f
  | _, fork a b => multiply v a * multiply v b

private theorem total_reflected {h : ℕ} (t : Layers G h) :
    (reflected t).total = diff t.total := by
  induction t with
  | leaf => rfl
  | fork a b ha hb => simp only [reflected, total, ha, hb, diff_mul]

private theorem mult_reflected {h : ℕ} (t : Layers G h) (v : Counts G → ℕ) :
    multiply v t.reflected = multiply (fun f => v (diff f)) t := by
  induction t with
  | leaf => rfl
  | fork a b ha hb => simp only [reflected, multiply, ha, hb]

/-- After h positive steps this counts equality of two sums of 2^(h-1) copies. -/
noncomputable def moment : ℕ → G → Counts G → ℕ
  | 0, x, f => f x
  | h+1, _, f => moment h 0 (diff f)

/-- The product of the individual layer moments controls the atom of their sum. -/
theorem dyadic {h : ℕ} (t : Layers G h) (x : G) :
    (t.total x)^(2^h) ≤ multiply (moment h x) t := by
  induction h generalizing x with
  | zero =>
    cases t with
    | leaf f => simp [total, multiply, moment]
  | succ h ih =>
    cases t with
    | fork a b =>
      have ha := ih a.reflected 0
      have hb := ih b.reflected 0
      rw [total_reflected, mult_reflected] at ha hb
      rw [total, multiply, pow_succ', pow_mul]
      refine (Nat.pow_le_pow_left (atomStep a.total b.total x) _).trans ?_
      rw [mul_pow]
      exact Nat.mul_le_mul ha hb

private theorem symm_diff (f : Counts G) :
    AddMonoidAlgebra.domCongr ℕ ℕ (AddEquiv.neg G) (diff f) = diff f := by
  let e := AddMonoidAlgebra.domCongr ℕ ℕ (AddEquiv.neg G)
  have hh : e (e f) = f := by
    apply Finsupp.ext
    intro y
    change f (- -y) = f y
    rw [neg_neg]
  change e (f * e f) = f * e f
  rw [map_mul, hh, mul_comm]

theorem moment_eq (h : ℕ) (x : G) (f : Counts G) :
    moment (h+1) x f = ((diff f)^(2^h)) 0 := by
  induction h generalizing x f with
  | zero => simp [moment]
  | succ h ih =>
    have hd : diff (diff f) = (diff f)^2 := by
      change diff f * AddMonoidAlgebra.domCongr ℕ ℕ (AddEquiv.neg G) (diff f) = _
      rw [symm_diff, pow_two]
    rw [moment, ih, hd, ← pow_mul, ← pow_succ']

theorem balanced (h : ℕ) (t : Layers G (h+1)) (x : G) :
    (t.total x)^(2^(h+1)) ≤ multiply (fun f => ((diff f)^(2^h)) 0) t := by
  have hm : moment (h+1) x = (fun f : Counts G => ((diff f)^(2^h)) 0) :=
    funext (moment_eq h x)
  rw [← hm]
  exact dyadic t x

#print axioms balanced

end Layers
end AdditiveQueries
