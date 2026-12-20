import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Defs
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace ExchangeFeedback
variable {I J : Type*} [Fintype I] [Fintype J]

/-- 0 blank, 1 trigger field, 2 query field. -/
def select (a : J → Fin 3) (h : ℕ) (j : J) : ℕ :=
  if (∑ u, if a u = 1 then 1 else 0 : ℕ) ≤ h ∧ a j = 2 then 1 else 0

theorem select_transport (a : J → Fin 3) (h : ℕ) (τ : J ≃ J) (j : J) :
    select (fun u => a (τ u)) h j = select a h (τ j) := by
  unfold select
  have he := Equiv.sum_comp τ (fun u => if a u = 1 then (1 : ℕ) else 0)
  simp only [he]

def score (a : I → J → Fin 3) (h : ℕ) (d c : I → J → ℕ) : ℕ :=
  ∑ i, ∑ j, (c i j + d i j * select (a i) h j)

def move {T : Type*} (σ : I ≃ I) (τ : I → J ≃ J) (f : I → J → T) : I → J → T :=
  fun i j => f (σ i) (τ i j)

theorem invariant (a : I → J → Fin 3) (h : ℕ) (d c : I → J → ℕ)
    (σ : I ≃ I) (τ : I → J ≃ J) :
    score (move σ τ a) h (move σ τ d) (move σ τ c) = score a h d c := by
  unfold score move
  simp only [select_transport]
  let f := fun i j => c i j + d i j * select (a i) h j
  change (∑ i, ∑ j, f (σ i) (τ i j)) = ∑ i, ∑ j, f i j
  calc
    _ = ∑ i, ∑ j, f (σ i) j := Finset.sum_congr rfl (fun i _ => Equiv.sum_comp (τ i) (f (σ i)))
    _ = _ := Equiv.sum_comp σ (fun i => ∑ j, f i j)

theorem budgets (p q : ℝ) (hp : 0 < p) (hs : p ≤ 1/1024) (hq : q = 1024*p) :
    5*p/3 < 2*p ∧ 2*p < 7*p/2 ∧ 2*p < 1/4 ∧
    2*p + 1/64 < 1/32 ∧ 2*p < q/128 := by
  constructor
  · linarith
  constructor
  · linarith
  constructor
  · linarith
  constructor <;> linarith

#print axioms select_transport
#print axioms invariant
#print axioms budgets
end ExchangeFeedback
