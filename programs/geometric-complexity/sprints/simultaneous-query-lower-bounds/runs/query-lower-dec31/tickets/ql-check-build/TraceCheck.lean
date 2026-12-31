import Mathlib.Data.Fin.VecNotation
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Ring.Int

/- Separate coefficient check of the restricted partial product in grid.md.
   Rows of the following arrays are the five products. Columns are ordered
   a,b,c,d',e for the left form, f',g,h,i for the middle and j,k,l,o for
   the last. All local and word coefficients are integers. -/
namespace TraceCheck
open Finset

def left : Fin 5 → Fin 5 → ℤ :=
  ![![1,1,0,0,0], ![1,0,1,0,0], ![1,0,0,1,0], ![1,0,0,0,1], ![-1,0,0,0,0]]
def mid : Fin 5 → Fin 4 → ℤ :=
  ![![1,0,1,0], ![0,0,0,1], ![0,-1,1,0], ![0,1,0,1], ![0,0,1,1]]
def last : Fin 5 → Fin 4 → ℤ :=
  ![![1,0,0,0], ![1,0,-1,0], ![0,1,0,0], ![0,1,1,0], ![1,1,0,0]]

def stage (a : Fin 5) (b c : Fin 4) (p : Fin 5) := left p a * mid p b * last p c

def sigma : Fin 5 → ℕ := ![1,2,3,2,3]
def sigma' : Fin 4 → ℕ := ![1,1,2,3]
def rho : Fin 5 → ℕ := ![1,1,1,2,2]
def rho' : Fin 4 → ℕ := ![1,2,1,2]
def kappa : Fin 4 → ℕ := ![1,2,1,1]
def kappa' : Fin 4 → ℕ := ![1,1,2,2]

def tr (a : Fin 5) (b c : Fin 4) : ℤ :=
  if sigma a = sigma' b ∧ kappa b = kappa' c ∧ rho a = rho' c then 1 else 0

def wt (a : Fin 5) (b c : Fin 4) : ℤ :=
  2 * ((if sigma' b = 1 then 1 else 0) - (if sigma a = 1 then 1 else 0)) +
    (if kappa' c = 2 then 1 else 0) - (if kappa b = 2 then 1 else 0)

set_option maxHeartbeats 1000000 in
private theorem test : ∀ (a : Fin 5) (b c : Fin 4),
    (wt a b c ≤ 0 → (∑ p, stage a b c p) = tr a b c) ∧
    (wt a b c < 0 → tr a b c = 0) := by
  decide +kernel

private theorem fifth : ∀ a, left 4 a ≠ 0 → sigma a = 1 := by decide

/-- A coefficient of the tensor power. A nonzero trace requires each local
    match. Weight balance and the number of first middle symbols are the
    only global hypotheses. -/
theorem pruned {m d : ℕ} (a : Fin m → Fin 5) (b c : Fin m → Fin 4)
    (balance : ∑ i, wt (a i) (b i) (c i) = 0)
    (ones : (univ.filter fun i => sigma (a i) = 1).card = 2*d) :
    (∑ x ∈ univ.filter (fun x : Fin m → Fin 5 =>
       (univ.filter fun i => x i = 4).card ≤ 2*d),
       ∏ i, stage (a i) (b i) (c i) (x i)) = ∏ i, tr (a i) (b i) (c i) := by
  calc
    _ = ∑ x : Fin m → Fin 5, ∏ i, stage (a i) (b i) (c i) (x i) := by
      apply sum_subset (filter_subset _ _)
      intro x hx h
      by_contra ne
      apply h
      refine mem_filter.mpr ⟨hx, ?_⟩
      rw [← ones]
      apply card_le_card
      intro i hi
      obtain ⟨hu, eq⟩ := mem_filter.mp hi
      refine mem_filter.mpr ⟨hu, fifth _ ?_⟩
      intro zero
      exact prod_ne_zero_iff.mp ne i hu (by simp [stage, eq, zero])
    _ = ∏ i, ∑ p, stage (a i) (b i) (c i) p :=
      (Fintype.prod_sum (fun i p => stage (a i) (b i) (c i) p)).symm
    _ = _ := by
      by_cases pos : ∀ i ∈ univ, 0 ≤ wt (a i) (b i) (c i)
      · have zero := (sum_eq_zero_iff_of_nonneg pos).mp balance
        exact prod_congr rfl fun i hi => (test _ _ _).1 (zero i hi).le
      · push_neg at pos
        obtain ⟨i, hi, neg⟩ := pos
        have miss := (test _ _ _).2 neg
        exact (prod_eq_zero hi ((test _ _ _).1 neg.le |>.trans miss)).trans
          (prod_eq_zero hi miss).symm

#print axioms pruned
end TraceCheck
