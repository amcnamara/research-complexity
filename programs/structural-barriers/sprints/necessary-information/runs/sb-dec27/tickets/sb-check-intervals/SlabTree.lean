import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Order

namespace SlabTree
open Finset
/-- A profile lists vertex counts by depth. The two numeric indices
of Profile are a path budget for marked vertices and the total number of marks.
At a mark list children in decreasing order of last occupied depth. -/
def step (a : ℕ → ℕ) : ℕ → ℕ
  | 0 => 1
  | t+1 => a t

inductive Profile : (ℕ → ℕ) → ℕ → ℕ → Prop where
  | stop (b : ℕ) : Profile (step fun _ => 0) b 0
  | idle {a b m} : Profile a b m → Profile (step a) b m
  | mark {k b : ℕ} (a : Fin k → ℕ → ℕ) (m : Fin k → ℕ)
      (sub : ∀ i, Profile (a i) b (m i))
      (ordered : ∀ i j, i < j → ∀ t, 0 < a j t → 0 < a i t) :
      Profile (step fun t => ∑ i, a i t) (b+1) (1 + ∑ i, m i)

def cap : ℕ → ℕ → ℕ
  | 0, _ => 0
  | b+1, w => (w+b).choose b

lemma atRoot {a b m} (h : Profile a b m) : a 0 = 1 := by
  cases h <;> rfl

lemma childRoom {k w : ℕ} (a : Fin k → ℕ)
    (ordered : ∀ i j, i < j → 0 < a j → 0 < a i)
    (bound : ∑ i, a i ≤ w) (i : Fin k) : a i ≤ w-i.val := by
  by_cases live : 0 < a i
  · have cost : ∑ j ∈ Iio i, 1 ≤ ∑ j ∈ Iio i, a j :=
      sum_le_sum fun j hj => ordered j i (mem_Iio.mp hj) live
    simp only [sum_const, smul_eq_mul, mul_one, Fin.card_Iio] at cost
    have used : a i + ∑ j ∈ Iio i, a j ≤ w := by
      rw [← sum_insert (show i ∉ Iio i by simp)]
      exact (sum_le_sum_of_subset (subset_univ _)).trans bound
    omega
  · omega

lemma addRow (b w : ℕ) :
    cap (b+1) (w+1) = cap b (w+1) + cap (b+1) w := by
  cases b with
  | zero => simp [cap]
  | succ b =>
    simp only [cap]
    rw [show w+1+(b+1) = (w+1+b).succ by omega, Nat.choose_succ_succ,
      show w+(b+1) = w+1+b by omega]

lemma fan (k b w : ℕ) (kw : k ≤ w) :
    1 + ∑ i : Fin k, cap b (w-i.val) ≤ cap (b+1) w := by
  induction k generalizing w with
  | zero =>
    simp only [Finset.univ_eq_empty, sum_empty, Nat.add_zero, cap]
    exact Nat.choose_pos (by omega)
  | succ k ih =>
    cases w with
    | zero => omega
    | succ w =>
      rw [Fin.sum_univ_succ, addRow b w]
      simp only [Fin.val_zero, Nat.sub_zero, Fin.val_succ, Nat.succ_sub_succ_eq_sub]
      have := ih w (by omega)
      omega

theorem bound {a b m} (h : Profile a b m) (w : ℕ) (thin : ∀ t, a t ≤ w) :
    m ≤ cap b w := by
  induction h generalizing w with
  | stop => exact Nat.zero_le _
  | idle _ ih => exact ih w (fun t => thin (t+1))
  | @mark k b a m sub ordered ih =>
    have children (t : ℕ) : ∑ i, a i t ≤ w := thin (t+1)
    have kw : k ≤ w := by
      have first (i : Fin k) := atRoot (sub i)
      simpa [first] using children 0
    refine le_trans (Nat.add_le_add_left (sum_le_sum ?_) 1) (fan k b w kw)
    intro i _
    apply ih i
    intro t
    exact childRoom (fun j => a j t)
      (fun j l lt => ordered j l lt t) (children t) i

#print axioms childRoom
#print axioms bound
end SlabTree
