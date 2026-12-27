import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators

/- F₂ dual witnesses for the product lower bound. The factors are the
   two local fibers. Each pair of restrictions of a low-degree monomial
   has at least one side killed by its local witness. -/
namespace ProductIsolation

abbrev Bit := ZMod 2

variable {A B I : Type} [Fintype A] [Fintype B] [Fintype I]

def test (u : A → Bit) (v : B → Bit) (p : A → B → Bit) : Bit :=
  ∑ x, ∑ y, u x * v y * p x y

theorem tensor (u f : A → Bit) (v g : B → Bit) :
    test u v (fun x y => f x * g y) = (∑ x, u x * f x) * ∑ y, v y * g y := by
  unfold test
  rw [Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro x _
  rw [Finset.mul_sum]
  exact Finset.sum_congr rfl (fun y _ => mul_mul_mul_comm _ _ _ _)

theorem low (u : A → Bit) (v : B → Bit) (f : I → A → Bit) (g : I → B → Bit)
    (da db : I → ℕ) (a b : ℕ)
    (ua : ∀ i, da i < a → (∑ x, u x * f i x) = 0)
    (vb : ∀ i, db i < b → (∑ y, v y * g i y) = 0)
    (small : ∀ i, da i + db i < a + b) :
    test u v (fun x y => ∑ i, f i x * g i y) = 0 := by
  have h : (∑ i, test u v (fun x y => f i x * g i y)) = 0 := by
    apply Finset.sum_eq_zero
    intro i _
    rw [tensor]
    by_cases t : da i < a
    · rw [ua i t, zero_mul]
    · have hv := small i
      rw [vb i (by omega), mul_zero]
  rw [← h]
  unfold test
  simp_rw [Finset.mul_sum]
  rw [Finset.sum_comm (s := Finset.univ (α := I))]
  exact Finset.sum_congr rfl (fun _ _ => Finset.sum_comm)

theorem point [DecidableEq A] [DecidableEq B] (u : A → Bit) (v : B → Bit)
    (x : A) (y : B) (hx : u x = 1) (hy : v y = 1) :
    test u v (fun a b => if a = x then (if b = y then 1 else 0) else 0) = 1 := by
  simp [test, mul_ite, hx, hy]

#print axioms tensor
#print axioms low
#print axioms point

end ProductIsolation
