import Mathlib.Topology.MetricSpace.Pseudo.Defs
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Floor.Ring
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
open Finset
noncomputable section
namespace Arity

/- A weighted multislice is given on distinct incoming Boolean signals.
The extra comparisons in compileGate are unweighted threshold gates with
finite repetitions (integer coefficients). The last gate reads each of
the original inputs and each of those comparison outputs once. -/

abbrev Bits (r : ℕ) := Fin r → Bool
variable {r k : ℕ}

def score (w : Fin r → ℝ) (x : Bits r) :=
  ∑ i, if x i then w i else 0

def size (x : Bits r) := ∑ i, (x i).toNat

def Repeated (g : Bits r → Bool) : Prop :=
  ∃ (u : Fin r → ℕ) (a : ℕ), ∀ x,
    g x = true ↔ a ≤ ∑ i, if x i then u i else 0

/-- On a finite cube, round upwards after scaling every strict miss away
from the threshold. This does not bound the written number of positions. -/
theorem repeatThreshold (w : Fin r → ℝ) (hw : ∀ i, 0 ≤ w i) (z : ℝ) :
    Repeated (fun x => decide (z ≤ score w x)) := by
  classical
  let fail := univ.filter (fun x : Bits r => score w x < z)
  let invgap (x : Bits r) := (r:ℝ) / (z - score w x)
  obtain ⟨M,hm⟩ := exists_nat_gt (∑ x ∈ fail, invgap x)
  have strict (x : Bits r) (hx : score w x < z) :
      (r:ℝ) < M * (z - score w x) := by
    have b : invgap x ≤ ∑ y ∈ fail, invgap y :=
      single_le_sum (f := invgap)
        (fun y hy => div_nonneg (Nat.cast_nonneg _) (sub_nonneg.mpr (mem_filter.mp hy).2.le))
        (mem_filter.mpr ⟨mem_univ x, hx⟩)
    exact (div_lt_iff₀ (sub_pos.mpr hx)).mp (b.trans_lt hm)
  let u (i : Fin r) := ⌈(M:ℝ) * w i⌉₊
  refine ⟨u, ⌈(M:ℝ)*z⌉₊, fun x => ?_⟩
  show decide (z ≤ score w x) = true ↔ _
  rw [decide_eq_true_eq,Nat.ceil_le,Nat.cast_sum]
  have hp : 0 ≤ (M:ℝ) := Nat.cast_nonneg M
  constructor
  · intro hz
    apply le_trans (mul_le_mul_of_nonneg_left hz hp)
    unfold score
    rw [mul_sum]
    refine sum_le_sum fun i _ => ?_
    cases h : x i
    · simp
    · simpa [u] using Nat.le_ceil ((M:ℝ)*w i)
  · intro accepted
    by_contra! miss
    have upper : (∑ i, ((if x i then u i else 0 : ℕ) : ℝ)) ≤
        (M:ℝ)*score w x + r := by
      unfold score
      rw [mul_sum, ← show (∑ _ : Fin r, (1:ℝ)) = r by simp, ← sum_add_distrib]
      refine sum_le_sum fun i _ => ?_
      cases h : x i
      · simp
      · simpa [u] using (Nat.ceil_lt_add_one (mul_nonneg hp (hw i))).le
    linarith [strict x miss]

theorem size_le (x : Bits r) : size x ≤ r := by
  simpa [size] using sum_le_sum (s := univ) (fun (i : Fin r) _ => Bool.toNat_le (x i))

private theorem increasing {x y : Bits r} (h : x ≤ y) : size x ≤ size y := by
  refine sum_le_sum fun i _ => ?_
  have hi := Bool.le_iff_imp.mp (h i)
  cases hx : x i <;> cases hy : y i <;> simp_all

/-- The last gate is monotone even when the extra bits have inconsistent
values. -/
def lastGate (f : Bits r → Bool) (t : ℕ) (p : Bits r × Bits k) :=
  decide (r+1+t < size p.1 + size p.2 ∨
    (r+1 ≤ size p.1 + size p.2 ∧ f p.1 = true))

def Last (g : Bits r × Bits k → Bool) (t : ℕ) : Prop :=
  Monotone g ∧
    (∀ x y, g (x,y) = true → r+1 ≤ size x + size y) ∧
    (∀ x y, g (x,y) = false → size x + size y ≤ r+1+t)

private theorem lastSpec (f : Bits r → Bool) (hf : Monotone f) (t : ℕ) :
    Last (lastGate (k := k) f t) t := by
  refine ⟨?_,?_,?_⟩
  · intro x y h
    have le := Nat.add_le_add (increasing h.1) (increasing h.2)
    simp only [Bool.le_iff_imp, lastGate, decide_eq_true_eq]
    rintro (hi | ⟨lo,b⟩)
    · exact Or.inl (hi.trans_le le)
    · exact Or.inr ⟨lo.trans le, (Bool.le_iff_imp.mp (hf h.1)) b⟩
  · intro x y pass
    simp only [lastGate, decide_eq_true_eq] at pass
    omega
  · intro x y fail
    simp only [lastGate, decide_eq_false_iff_not] at fail
    omega

private theorem prefixCount (a : ℕ) (ha : a ≤ k) :
    size (fun i : Fin k => decide (i.val < a)) = a := by
  have sets : (range k).filter (fun i => i < a) = range a := by
    ext i
    simp
    omega
  unfold size
  rw [Fin.sum_univ_eq_sum_range (fun i => (decide (i < a)).toNat) k]
  have bit (i : ℕ) : (decide (i < a)).toNat = if i < a then 1 else 0 := by
    by_cases h : i < a <;> simp [h]
  simp only [bit]
  rw [← sum_filter,sets,sum_const,card_range]
  simp

def aux (w : Fin r → ℝ) (a : ℝ) (t : ℕ) (x : Bits r) (j : Fin (r+t+2)) :=
  decide (a + j.val - r ≤ score (fun i => w i - 1) x)

private theorem decompose (w : Fin r → ℝ) (x : Bits r) :
    score (fun i => w i - 1) x = score w x - size x := by
  unfold score size
  rw [Nat.cast_sum,← sum_sub_distrib]
  refine sum_congr rfl fun i _ => ?_
  cases h : x i <;> simp

/-- Exact integer span t when the original real span is strictly below t+1.
No restriction on arity or magnitude beyond w i ≥ 1. -/
theorem compileGate (f : Bits r → Bool) (w : Fin r → ℝ) (a D : ℝ) (t : ℕ)
    (hw : ∀ i, 1 ≤ w i) (ht : D < (t:ℝ) + 1)
    (hf : Monotone f) (yes : ∀ x, f x = true → a ≤ score w x)
    (no : ∀ x, f x = false → score w x ≤ a + D) :
    ∃ (g : Bits r × Bits (r+t+2) → Bool) (q : Bits r → Bits (r+t+2)),
      Last g t ∧ (∀ j, Repeated (fun x => q x j)) ∧
      ∀ x, g (x, q x) = f x := by
  refine ⟨lastGate f t, aux w a t, lastSpec f hf t,
    fun j => repeatThreshold (fun i => w i - 1) (fun i => sub_nonneg.mpr (hw i))
      (a + j.val - r), fun x => ?_⟩
  have cap := size_le x
  cases h : f x
  · have low := no x h
    have inc : aux w a t x ≤ (fun j => decide (j.val < r+1+t-size x)) := by
      intro j
      simp only [aux,Bool.le_iff_imp,decide_eq_true_eq,decompose]
      intro hj
      have lt : j.val + size x < r+1+t := by
        exact_mod_cast (show (j.val:ℝ) + size x < r+1+t by linarith)
      omega
    have bound := increasing inc
    rw [prefixCount _ (by omega)] at bound
    rw [lastGate, decide_eq_false_iff_not]
    rintro (hi | ⟨_,bad⟩)
    · change r+1+t < size x + size (aux w a t x) at hi
      omega
    · exact Bool.false_ne_true (h.symm.trans bad)
  · have high := yes x h
    have inc : (fun j => decide (j.val < r+1-size x)) ≤ aux w a t x := by
      intro j
      simp only [aux,Bool.le_iff_imp,decide_eq_true_eq,decompose]
      intro hj
      have le : (j.val:ℝ) + size x ≤ r := by
        exact_mod_cast (show j.val + size x ≤ r by omega)
      linarith
    have bound := increasing inc
    rw [prefixCount _ (by omega)] at bound
    rw [lastGate, decide_eq_true_eq]
    refine Or.inr ⟨?_, h⟩
    change r+1 ≤ size x + size (aux w a t x)
    omega


/-- S consists of the t cheapest positions, and b is the next weight.
The input hypotheses are the two sides of the cut in sorted order plus
strict overflow on adding the next position. -/
theorem cheapest (f : Bits r → Bool) (w : Fin r → ℝ) (a D b : ℝ)
    (S : Finset (Fin r)) (hb : 0 < b)
    (cheap : ∀ i ∈ S, w i ≤ b) (other : ∀ i ∉ S, b ≤ w i)
    (overflow : D < (∑ i ∈ S, w i) + b)
    (hf : Monotone f) (yes : ∀ x, f x = true → a ≤ score w x)
    (no : ∀ x, f x = false → score w x ≤ a + D) :
    ∃ (g : Bits r × Bits (r+S.card+2) → Bool) (q : Bits r → Bits (r+S.card+2)),
      Last g S.card ∧ (∀ j, Repeated (fun x => q x j)) ∧
      ∀ x, g (x, q x) = f x := by
  classical
  let inc (i : Fin r) := if i ∈ S then b - w i else 0
  have hi (i) : 0 ≤ inc i := by
    unfold inc
    split
    · exact sub_nonneg.mpr (cheap i ‹_›)
    · exact le_rfl
  let v (i : Fin r) := (w i + inc i) / b
  have hv (i) : 1 ≤ v i := by
    apply (le_div_iff₀ hb).2
    unfold inc
    split
    · linarith
    · linarith [other i ‹_›]
  let E := ∑ i, inc i
  have e : E = S.card * b - ∑ i ∈ S, w i := by
    unfold E inc
    rw [← sum_filter, show univ.filter (fun i => i ∈ S) = S by ext; simp,
      sum_sub_distrib,sum_const,nsmul_eq_mul]
  have sc (x : Bits r) : score v x = (score w x + score inc x) / b := by
    unfold score v
    rw [← sum_add_distrib, div_eq_mul_inv, Finset.sum_mul]
    refine sum_congr rfl fun i _ => ?_
    cases hx : x i <;> simp [div_eq_mul_inv]
  refine compileGate f v (a/b) ((D+E)/b) S.card hv
    ((div_lt_iff₀ hb).2 (by rw [e]; linarith)) hf ?_ ?_
  · intro x hx
    rw [sc]
    have pos : 0 ≤ score inc x := by
      refine sum_nonneg fun i _ => ?_
      split
      · exact hi i
      · exact le_rfl
    exact div_le_div_of_nonneg_right (by linarith [yes x hx]) hb.le
  · intro x hx
    rw [sc,← add_div]
    have le : score inc x ≤ E := by
      refine sum_le_sum fun i _ => ?_
      split
      · exact le_rfl
      · exact hi i
    exact div_le_div_of_nonneg_right (by linarith [no x hx]) hb.le

#print axioms repeatThreshold
#print axioms compileGate
#print axioms cheapest

end Arity
end
