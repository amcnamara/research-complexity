import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Sampling, degree repair and the uniform lower bound in proof.md.
U indexes rows, sample slots and table letters. The finite sample space Ω
indexes equally likely outcomes of one request, possibly with repetitions.
w is γ / h, so w * A.card is γ times the density of A. -/

namespace SparseBatches
noncomputable section
open Finset Real

variable {U Ω : Type*} [DecidableEq U]

def misses {I : Type*} [Fintype I] (T : I → Finset U) (A : Finset U) : ℕ :=
  (univ.filter fun i => Disjoint (T i) A).card

variable [Fintype U]

def moment (w : ℝ) (T : U → Finset U) (A : Finset U) : ℝ :=
  (1 + w * A.card) ^ misses T A

section Sampling
variable [Fintype Ω]

/-- Exact product formula before division by the number of sample tuples. -/
theorem factor (T : Ω → Finset U) (w : ℝ) (A : Finset U) :
    (∑ x : U → Ω, moment w (T ∘ x) A) =
      ((Fintype.card Ω : ℝ) + w * A.card * misses T A) ^ Fintype.card U := by
  let g : Ω → ℝ := fun o => if Disjoint (T o) A then 1 + w * A.card else 1
  have one : ∑ o, g o = (Fintype.card Ω : ℝ) + w * A.card * misses T A := by
    have eq (o : Ω) : g o = 1 + w * A.card * (if Disjoint (T o) A then 1 else 0) := by
      unfold g
      split <;> simp
    simp only [eq, sum_add_distrib, ← mul_sum, sum_boole, misses, sum_const, card_univ,
      nsmul_eq_mul, mul_one]
  have each (x : U → Ω) : moment w (T ∘ x) A = ∏ j, g (x j) := by
    simp only [g, prod_ite, prod_const, prod_const_one, mul_one, moment, misses,
      Function.comp_apply, one_pow]
  simp_rw [each]
  rw [← Fintype.prod_sum (fun (_ : U) (o : Ω) => g o)]
  simp only [one, prod_const, card_univ]

/-- (2) gives a single sample tuple satisfying (3) for every support. -/
theorem simultaneous [Nonempty Ω] (T : Ω → Finset U) (w : ℝ) (hw : 0 ≤ w)
    (one : ∀ A : Finset U, w * A.card * misses T A ≤ (Fintype.card Ω : ℝ)) :
    ∃ x : U → Ω, ∀ A, moment w (T ∘ x) A ≤ 4 ^ Fintype.card U := by
  classical
  have total : (∑ x : U → Ω, ∑ A, moment w (T ∘ x) A) ≤
      ∑ _x : U → Ω, (4 : ℝ) ^ Fintype.card U := by
    rw [sum_comm]
    calc
      _ ≤ ∑ _A : Finset U, (2 * (Fintype.card Ω : ℝ)) ^ Fintype.card U := by
        apply sum_le_sum
        intro A _
        rw [factor]
        exact pow_le_pow_left₀ (by positivity) (by linarith [one A]) _
      _ = _ := by
        simp only [sum_const, card_univ, Fintype.card_finset, Fintype.card_fun, nsmul_eq_mul,
          Nat.cast_pow, Nat.cast_ofNat, ← mul_pow]
        ring
  obtain ⟨x, _, hx⟩ := exists_le_of_sum_le univ_nonempty total
  refine ⟨x, fun A => le_trans ?_ hx⟩
  exact single_le_sum (f := moment w (T ∘ x))
    (fun B _ => by unfold moment; positivity) (mem_univ A)

end Sampling

def degree (T : U → Finset U) (u : U) : ℕ :=
  (univ.filter fun j => u ∈ T j).card

def heavy (T : U → Finset U) (s : ℕ) := univ.filter fun u => s < degree T u

def trim (T : U → Finset U) (Z : Finset U) (j : U) := T j \ Z

theorem repair (T : U → Finset U) (s : ℕ) (u : U) :
    degree (trim T (heavy T s)) u ≤ s := by
  by_cases hi : s < degree T u
  · have hu : u ∈ heavy T s := mem_filter.mpr ⟨mem_univ _, hi⟩
    simp [degree, trim, hu]
  · refine le_trans (card_le_card ?_) (le_of_not_gt hi)
    intro j hj
    exact mem_filter.mpr ⟨mem_univ _, (mem_sdiff.mp (mem_filter.mp hj).2).1⟩

/-- Deterministic incidence budget for deleting the heavy rows. -/
theorem budget (T : U → Finset U) (n s : ℕ) (size : ∀ j, (T j).card ≤ n) :
    (heavy T s).card * (s + 1) ≤ Fintype.card U * n := by
  have count : ∑ u, degree T u = ∑ j, (T j).card := by
    calc
      _ = ∑ u, ∑ j, if u ∈ T j then 1 else (0 : ℕ) := by simp [sum_boole, degree]
      _ = _ := by rw [sum_comm]; simp [sum_boole]
  calc
    _ = ∑ _u ∈ heavy T s, (s+1) := by simp
    _ ≤ ∑ u ∈ heavy T s, degree T u := sum_le_sum fun _ hu => Nat.succ_le_of_lt (mem_filter.mp hu).2
    _ ≤ ∑ u, degree T u := sum_le_univ_sum_of_nonneg fun _ => Nat.zero_le _
    _ = _ := count
    _ ≤ ∑ _j : U, n := sum_le_sum fun j _ => size j
    _ = _ := by simp

theorem trim_misses (T : U → Finset U) (Z A : Finset U) :
    misses (trim T Z) A = misses T (A \ Z) := by
  have same (j : U) : Disjoint (trim T Z j) A ↔ Disjoint (T j) (A \ Z) := by
    simp only [disjoint_left, trim, mem_sdiff]
    exact ⟨fun h a ha hz => h ⟨ha, hz.2⟩ hz.1, fun h a ha hm => h ha.1 ⟨hm, ha.2⟩⟩
  unfold misses
  congr 1
  exact filter_congr fun j _ => same j

/-- The added one in the moment pays for trimming. Z can depend on T. -/
theorem survive (T : U → Finset U) (w : ℝ) (hw : 0 ≤ w)
    (cert : ∀ A, moment w T A ≤ 4 ^ Fintype.card U)
    (Z : Finset U) (paid : w * Z.card ≤ 1) (A : Finset U) :
    (w * A.card) ^ misses (trim T Z) A ≤ 4 ^ Fintype.card U := by
  have sub : (A.card : ℝ) ≤ ((A \ Z).card : ℝ) + Z.card := by
    exact_mod_cast (card_le_card_sdiff_add_card (s := A) (t := Z))
  rw [trim_misses]
  apply le_trans _ (cert (A \ Z))
  exact pow_le_pow_left₀ (by positivity)
    (by linarith [mul_le_mul_of_nonneg_left sub hw]) _

/-- The same tuple enforces the two caps and the first half of (4). -/
theorem sparse [Fintype Ω] [Nonempty Ω] (T : Ω → Finset U)
    (w : ℝ) (hw : 0 ≤ w) (n s : ℕ) (size : ∀ o, (T o).card ≤ n)
    (slack : w * Fintype.card U * n ≤ s)
    (one : ∀ A : Finset U, w * A.card * misses T A ≤ (Fintype.card Ω : ℝ)) :
    ∃ (x : U → Ω) (S : U → Finset U),
      (∀ j, S j ⊆ T (x j) ∧ (S j).card ≤ n) ∧ (∀ u, degree S u ≤ s) ∧
      ∀ A : Finset U, (w * A.card) ^ misses S A ≤ 4 ^ Fintype.card U := by
  obtain ⟨x, hx⟩ := simultaneous T w hw one
  let R := T ∘ x
  let Z := heavy R s
  have b : (Z.card : ℝ) * (s + 1 : ℝ) ≤ (Fintype.card U : ℝ) * n := by
    exact_mod_cast budget R n s (fun j => size (x j))
  have paid : w * Z.card ≤ 1 := by
    apply le_of_mul_le_mul_right _ (show (0 : ℝ) < s + 1 by positivity)
    linarith [mul_le_mul_of_nonneg_left b hw]
  refine ⟨x, trim R Z, ?_, repair R s, survive R w hw hx Z paid⟩
  intro j
  have sub : trim R Z j ⊆ T (x j) := sdiff_subset
  exact ⟨sub, (card_le_card sub).trans (size (x j))⟩

def density (A : Finset U) := (A.card : ℝ) / Fintype.card U

theorem one_index [Nonempty U] (S : U → Finset U) (γ : ℝ) (hγ : 1 < γ)
    (A : Finset U) (ha : A.Nonempty)
    (base : (γ / Fintype.card U * A.card) ^ misses S A ≤ 4 ^ Fintype.card U) :
    log γ * misses S A ≤ Fintype.card U * (log 4 - log (density A)) := by
  have sh : 0 < (Fintype.card U : ℝ) := by exact_mod_cast Fintype.card_pos
  have sa : 0 < (A.card : ℝ) := by exact_mod_cast card_pos.mpr ha
  have pos : 0 < density A := div_pos sa sh
  have hi : density A ≤ 1 := (div_le_one sh).mpr (by exact_mod_cast card_le_univ A)
  have hp : 0 < γ := zero_lt_one.trans hγ
  rw [div_mul_eq_mul_div, mul_div_assoc] at base
  change (γ * density A) ^ misses S A ≤ (4 : ℝ) ^ Fintype.card U at base
  have logs := log_le_log (by positivity) base
  rw [log_pow, log_pow, log_mul hp.ne' pos.ne'] at logs
  have le : (misses S A : ℝ) ≤ Fintype.card U := by
    exact_mod_cast card_le_univ (univ.filter fun j => Disjoint (S j) A)
  linarith only [logs, mul_le_mul_of_nonpos_right le (log_nonpos pos.le hi)]

/-- (7) for every family of supports satisfying the permutation count (6)
and the per-slot consequence of the common-reader bound (5). -/
theorem report [Nonempty U] (S : U → Finset U) (γ q : ℝ) (hγ : 1 < γ)
    (cert : ∀ A : Finset U, (γ / Fintype.card U * A.card) ^ misses S A ≤ 4 ^ Fintype.card U)
    (A : U → Finset U) (ha : ∀ i, (A i).Nonempty)
    (count : (∑ i, -log (density (A i))) ≤ Fintype.card U * (1 + log 2))
    (cap : ∀ j, (Fintype.card U : ℝ) - q ≤
      ∑ i, if Disjoint (S j) (A i) then (1 : ℝ) else 0) :
    Fintype.card U * (1 - (1 + log 8) / log γ) ≤ q := by
  have sh : 0 < (Fintype.card U : ℝ) := by exact_mod_cast Fintype.card_pos
  have hp := log_pos hγ
  have upper := sum_le_sum (s := univ) fun i _ =>
    one_index S γ hγ (A i) (ha i) (cert (A i))
  rw [← mul_sum, ← mul_sum, sum_sub_distrib, sum_const, card_univ, nsmul_eq_mul] at upper
  rw [sum_neg_distrib] at count
  have lower := sum_le_sum (s := univ) fun j _ => cap j
  rw [sum_const, card_univ, nsmul_eq_mul, sum_comm] at lower
  simp only [sum_boole] at lower
  have cost : log 8 = log 4 + log 2 := by
    rw [← log_mul (by norm_num : (4 : ℝ) ≠ 0) (by norm_num : (2 : ℝ) ≠ 0)]
    norm_num
  have small : log γ * (Fintype.card U - q) ≤ Fintype.card U * (1 + log 8) := by
    rw [cost]
    apply le_of_mul_le_mul_left _ sh
    unfold misses at upper
    linarith only [mul_le_mul_of_nonneg_left lower hp.le, upper,
      mul_le_mul_of_nonneg_left count sh.le]
  rw [mul_sub, mul_one, ← mul_div_assoc, sub_le_comm, le_div_iff₀ hp]
  linarith only [small]

/-- Choose the tuple and enforce both caps before quantifying over supplier
supports. The support premises are unchanged even for rows of degree zero. -/
theorem sparse_report [Fintype Ω] [Nonempty Ω] [Nonempty U]
    (T : Ω → Finset U) (γ : ℝ) (hγ : 1 < γ) (n s : ℕ) (size : ∀ o, (T o).card ≤ n)
    (slack : γ * n ≤ s)
    (one : ∀ A, γ * density A * misses T A ≤ (Fintype.card Ω : ℝ)) :
    ∃ (x : U → Ω) (S : U → Finset U),
      (∀ j, S j ⊆ T (x j) ∧ (S j).card ≤ n) ∧ (∀ u, degree S u ≤ s) ∧
      ∀ (A : U → Finset U) (q : ℝ), (∀ i, (A i).Nonempty) →
        (∑ i, -log (density (A i))) ≤ Fintype.card U * (1 + log 2) →
        (∀ j, (Fintype.card U : ℝ) - q ≤
          ∑ i, if Disjoint (S j) (A i) then (1 : ℝ) else 0) →
        Fintype.card U * (1 - (1 + log 8) / log γ) ≤ q := by
  have sh : 0 < (Fintype.card U : ℝ) := by exact_mod_cast Fintype.card_pos
  have hp : 0 < γ := zero_lt_one.trans hγ
  have cost : γ / Fintype.card U * Fintype.card U * n ≤ s := by
    rw [div_mul_cancel₀ _ sh.ne']
    exact slack
  have per (A : Finset U) :
      γ / Fintype.card U * A.card * misses T A ≤ (Fintype.card Ω : ℝ) := by
    rw [div_mul_eq_mul_div, mul_div_assoc]
    exact one A
  obtain ⟨x, S, sub, deg, cert⟩ := sparse T _ (div_nonneg hp.le sh.le) n s size cost per
  exact ⟨x, S, sub, deg, fun A q => report S γ q hγ cert A⟩

#print axioms sparse_report
#print axioms factor
#print axioms simultaneous
#print axioms repair
#print axioms budget
#print axioms trim_misses
#print axioms survive
#print axioms sparse
#print axioms one_index
#print axioms report

end
end SparseBatches
