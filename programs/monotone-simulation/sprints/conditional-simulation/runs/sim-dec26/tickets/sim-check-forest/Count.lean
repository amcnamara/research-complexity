import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

namespace ForestCheck
open Finset

/-- With b+1 data positions and h fixed highs, the number of marked
configurations before requiring eligibility, counted in two orders. -/
theorem marked (b h : ℕ) (x : Bool) :
    (b + 1) * b.choose h =
      (b + 1).choose (if x then h + 1 else h) *
        (if x then h + 1 else b + 1 - h) := by
  cases x
  · exact (Nat.mul_comm _ _).trans (Nat.choose_mul_succ_eq b h)
  · exact Nat.succ_mul_choose_eq b h

/-- Removing t requested locations from a k+1 element reserve loses
at most t times the number of size-(u+1) sets containing one location. -/
theorem loss (k u t : ℕ) (ht : t ≤ k + 1) :
    (k + 1).choose (u + 1) ≤ (k + 1 - t).choose (u + 1) + t * k.choose u := by
  induction t with
  | zero => simp
  | succ t ih =>
    have h := ih (by omega)
    have step : k + 1 - t = (k - t) + 1 := by omega
    have smaller := Nat.choose_le_choose u (Nat.sub_le k t)
    rw [step, Nat.choose_succ_succ (k - t) u, Nat.succ_eq_add_one u] at h
    rw [show k + 1 - (t + 1) = k - t by omega, Nat.succ_mul]
    omega

theorem reserve (k u t : ℕ) (ht : t ≤ k + 1) (hu : u ≤ k) :
    1 - (t : ℝ) * (u + 1) / (k + 1) ≤
      ((k + 1 - t).choose (u + 1) : ℝ) / (k + 1).choose (u + 1) := by
  have hc : 0 < ((k + 1).choose (u + 1) : ℝ) := by
    exact_mod_cast Nat.choose_pos (Nat.succ_le_succ hu)
  have hk : 0 < (k : ℝ) + 1 := by linarith [Nat.cast_nonneg (α := ℝ) k]
  have hi : ((k : ℝ) + 1) * k.choose u = (k + 1).choose (u + 1) * ((u : ℝ) + 1) := by
    exact_mod_cast Nat.succ_mul_choose_eq k u
  have hl : ((k + 1).choose (u + 1) : ℝ) ≤
      ((k + 1 - t).choose (u + 1) : ℝ) + (t : ℝ) * k.choose u := by
    exact_mod_cast loss k u t ht
  field_simp
  rw [div_le_div_iff₀ hk hc]
  linarith [congrArg (fun z : ℝ => (t : ℝ) * z) hi, mul_le_mul_of_nonneg_right hl hk.le]

variable {E I : Type} [DecidableEq E]

/-- Count the legal choices of a live location over one reference group. -/
theorem clean (S Q T : Finset E) (z e : ℝ) (hz : 0 < z)
    (h : (1 - e) * z ≤ ((S ∩ Q).card : ℝ)) :
    1 - (e + ((Q ∩ T).card : ℝ) / z) ≤ (((S ∩ Q) \ T).card : ℝ) / z := by
  have sub : (S ∩ Q) ∩ T ⊆ Q ∩ T := by
    intro a ha
    simp only [mem_inter] at *
    exact ⟨ha.1.2, ha.2⟩
  have count : ((S ∩ Q).card : ℝ) ≤
      (((S ∩ Q) \ T).card : ℝ) + ((Q ∩ T).card : ℝ) := by
    exact_mod_cast (card_sdiff_add_card_inter (S ∩ Q) T).symm.le.trans
      (Nat.add_le_add_left (card_le_card sub) _)
  field_simp
  rw [div_le_div_iff₀ hz hz]
  linarith [mul_le_mul_of_nonneg_right count hz.le, mul_le_mul_of_nonneg_right h hz.le]

/-- Uncapped factors are allowed. A factor can exceed one when the
winning index has unusually many matches in a group. -/
theorem product (groups : Finset I) (f b : I → ℝ)
    (b0 : ∀ i ∈ groups, 0 ≤ b i) (total : ∑ i ∈ groups, b i ≤ 1)
    (low : ∀ i ∈ groups, 1 - b i ≤ f i) :
    1 - ∑ i ∈ groups, b i ≤ ∏ i ∈ groups, f i := by
  classical
  induction groups using Finset.induction_on with
  | empty => simp
  | @insert i s hi ih =>
    rw [sum_insert hi] at total ⊢
    rw [prod_insert hi]
    have bi := b0 i (mem_insert_self i s)
    have bs (j : I) (hj : j ∈ s) := b0 j (mem_insert_of_mem hj)
    have bs0 := sum_nonneg bs
    have li := low i (mem_insert_self i s)
    have ls := ih bs (by linarith) (fun j hj => low j (mem_insert_of_mem hj))
    have mul := mul_le_mul li ls (by linarith) (by linarith)
    nlinarith [mul_nonneg bi bs0]

/-- Lower bound the ratio of the successful wiring mass to reference
mass at a fixed good graph, for the one answer selected there. Here z
is the expected match count, Q the eligible positions, S the matches,
and T the requested negative labels. -/
theorem fiber (groups : Finset I) (S Q : I → Finset E) (T : Finset E)
    (z : I → ℝ) (e : ℝ) (k u t : ℕ)
    (ht : t ≤ k + 1) (hu : u ≤ k) (he : 0 ≤ e)
    (hz : ∀ i ∈ groups, 0 < z i)
    (good : ∀ i ∈ groups, (1 - e) * z i ≤ ((S i ∩ Q i).card : ℝ))
    (budget : (t : ℝ) * (u + 1) / (k + 1) +
      (∑ i ∈ groups, (e + ((Q i ∩ T).card : ℝ) / z i)) ≤ 3 / 4) :
    1 / 4 ≤ ((k + 1 - t).choose (u + 1) : ℝ) / (k + 1).choose (u + 1) *
      ∏ i ∈ groups, (((S i ∩ Q i) \ T).card : ℝ) / z i := by
  let b (i : I) := e + ((Q i ∩ T).card : ℝ) / z i
  let f (i : I) := (((S i ∩ Q i) \ T).card : ℝ) / z i
  have b0 (i : I) (hi : i ∈ groups) : 0 ≤ b i :=
    add_nonneg he (div_nonneg (Nat.cast_nonneg _) (hz i hi).le)
  have r0 : 0 ≤ (t : ℝ) * (u + 1) / (k + 1) := by
    have one : (0 : ℝ) ≤ 1 := zero_le_one
    exact div_nonneg (mul_nonneg (Nat.cast_nonneg _) (add_nonneg (Nat.cast_nonneg _) one))
      (add_nonneg (Nat.cast_nonneg _) one)
  change _ + (∑ i ∈ groups, b i) ≤ _ at budget
  have sub : (∑ i ∈ groups, b i) ≤ 1 := by linarith
  have data := product groups f b b0 sub fun i hi =>
    clean (S i) (Q i) T (z i) e (hz i hi) (good i hi)
  have spare := reserve k u t ht hu
  have nonneg := sum_nonneg b0
  have bound := mul_le_mul spare data (by linarith) (by linarith)
  change 1 / 4 ≤ _ * ∏ i ∈ groups, f i
  nlinarith [mul_nonneg r0 nonneg]

#print axioms product
#print axioms fiber
#print axioms marked
#print axioms loss
#print axioms reserve
#print axioms clean
end ForestCheck
