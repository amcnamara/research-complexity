import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/- The dual form is derived in square.md. Entries include zeros, and dual
   variables on zeros need not vanish. The atom predicate is independent
   of the table. For each cut use the rank-one nonnegative arrays. -/
namespace PaidCuts

variable {E C I : Type} [Fintype E] [Fintype I]

def Dual (atom : C → (E → ℝ) → Prop) (X : E → ℝ) (z : C → E → ℝ) : Prop :=
  (∀ c e, 0 ≤ z c e) ∧ ∀ c R, atom c R → R ≤ X → ∑ e, R e * z c e ≤ 1

-- Use the same geometric mean, hence the same prices, for all the pieces.
def Cap (atom : C → (E → ℝ) → Prop) (g : (C → ℝ) → ℝ) (X : E → ℝ) (b : ℝ) : Prop :=
  ∀ z, Dual atom X z → ∑ e, X e * g (fun c => z c e) ≤ b

theorem restrict {atom : C → (E → ℝ) → Prop} {X Y : E → ℝ} {z : C → E → ℝ}
    (h : Dual atom X z) (sub : Y ≤ X) : Dual atom Y z :=
  ⟨h.1, fun c R a b => h.2 c R a (b.trans sub)⟩

theorem cover {atom : C → (E → ℝ) → Prop} {g : (C → ℝ) → ℝ}
    (pos : ∀ v, (∀ c, 0 ≤ v c) → 0 ≤ g v)
    {X : E → ℝ} {Y : I → E → ℝ} {t b : I → ℝ}
    (ht : ∀ i, 0 ≤ t i) (sub : ∀ i, Y i ≤ X)
    (pay : ∀ e, X e ≤ ∑ i, t i * Y i e) (cost : ∀ i, Cap atom g (Y i) (b i)) :
    Cap atom g X (∑ i, t i * b i) := by
  intro z hz
  let w := fun e => g (fun c => z c e)
  calc
    _ ≤ ∑ e, (∑ i, t i * Y i e) * w e :=
      Finset.sum_le_sum fun e _ => mul_le_mul_of_nonneg_right (pay e)
        (pos _ fun c => hz.1 c e)
    _ = ∑ i, t i * ∑ e, Y i e * w e := by
      simp only [Finset.sum_mul, Finset.mul_sum, mul_assoc]
      rw [Finset.sum_comm]
    _ ≤ _ := Finset.sum_le_sum fun i _ =>
      mul_le_mul_of_nonneg_left (cost i z (restrict hz (sub i))) (ht i)

-- A fixed positive linear map can be arbitrarily nonlocal.
theorem transfer {A : Type} [Fintype A] {atom : C → (E → ℝ) → Prop}
    {g : (C → ℝ) → ℝ} (pos : ∀ v, (∀ c, 0 ≤ v c) → 0 ≤ g v)
    (L : E → A → ℝ) (hL : ∀ e a, 0 ≤ L e a)
    {S : A → ℝ} {U : I → A → ℝ} {t : I → ℝ} {K : ℝ}
    (ht : ∀ i, 0 ≤ t i) (sub : ∀ i, U i ≤ S)
    (pay : ∀ a, S a ≤ ∑ i, t i * U i a)
    (cost : ∀ i, Cap atom g (fun e => ∑ a, L e a * U i a) K) :
    Cap atom g (fun e => ∑ a, L e a * S a) ((∑ i, t i) * K) := by
  rw [Finset.sum_mul]
  apply cover (Y := fun i e => ∑ a, L e a * U i a) (b := fun _ => K) pos ht _ _ cost
  · exact fun i e => Finset.sum_le_sum fun a _ =>
      mul_le_mul_of_nonneg_left (sub i a) (hL e a)
  · intro e
    calc
      _ ≤ ∑ a, L e a * ∑ i, t i * U i a :=
        Finset.sum_le_sum fun a _ => mul_le_mul_of_nonneg_left (pay a) (hL e a)
      _ = _ := by
        simp only [Finset.mul_sum]
        rw [Finset.sum_comm]
        exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun a _ =>
          mul_left_comm _ _ _

#print axioms restrict
#print axioms cover
#print axioms transfer
end PaidCuts
