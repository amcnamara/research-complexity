import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

namespace ChangedWords
open Finset
open scoped Classical
variable {X Ω I J : Type} [Fintype X] [Fintype Ω] [Fintype I] [Fintype J]

/- noise x is the sample inclusion indicator divided by the inclusion
   probability, minus one. Pairwise uncorrelated rows suffice here.
   g includes the distance polynomial and the signed test. -/
theorem second_moment (mass : Ω → ℝ) (noise : X → Ω → ℝ)
    (row g : X → ℝ) (B V T : ℝ) (hv : 0 ≤ V)
    (hcross : ∀ x y, x ≠ y → ∑ u, mass u * (noise x u * noise y u) = 0)
    (hdiag : ∀ x, ∑ u, mass u * (noise x u * noise x u) ≤ V)
    (hg : ∀ x, (g x)^2 ≤ B^2) (hrow : ∑ x, (row x)^2 ≤ T) :
    ∑ u, mass u * (∑ x, row x * g x * noise x u)^2 ≤ T * B^2 * V := by
  let b := fun x => row x * g x
  calc
    _ = ∑ x, ∑ y, (b x * b y) * ∑ u, mass u * (noise x u * noise y u) := by
      simp only [b, pow_two, sum_mul, mul_sum]
      rw [sum_comm]
      refine sum_congr rfl fun x _ => ?_
      rw [sum_comm]
      exact sum_congr rfl fun y _ => sum_congr rfl fun u _ => by ring
    _ ≤ ∑ x, (row x)^2 * B^2 * V := by
      refine sum_le_sum fun x _ => ?_
      rw [sum_eq_single x]
      · rw [← pow_two]
        apply le_trans (mul_le_mul_of_nonneg_left (hdiag x) (sq_nonneg _))
        dsimp [b]
        rw [mul_pow]
        exact mul_le_mul_of_nonneg_right
          (mul_le_mul_of_nonneg_left (hg x) (sq_nonneg _)) hv
      · intro y _ hy
        rw [hcross x y (Ne.symm hy), mul_zero]
      · simp
    _ ≤ _ := by
      rw [← sum_mul, ← sum_mul]
      exact mul_le_mul_of_nonneg_right
        (mul_le_mul_of_nonneg_right hrow (sq_nonneg _)) hv

/- Multiply by the requested endpoint sign before applying this lemma.
   The diagonal in the local sum is then the desired bit. -/
omit [Fintype X] in
theorem sparse (N : Finset X) (term : X → ℝ) (v mean sample rounded δ : ℝ)
    (hg : ∀ i ∈ N, |term i| ≤ δ) (hN : (N.card : ℝ) * δ ≤ 1/8)
    (identity : mean = v + ∑ i ∈ N, term i)
    (estimate : |sample - mean| ≤ 1/8) (fixed : |rounded - sample| ≤ 1/8)
    (bit : v = 0 ∨ v = 1) : (1/2 < rounded ↔ v = 1) := by
  have h : |∑ i ∈ N, term i| ≤ 1/8 := by
    apply (abs_sum_le_sum_abs _ _).trans
    have b := sum_le_sum (s := N) hg
    rw [sum_const, nsmul_eq_mul] at b
    exact b.trans hN
  rw [abs_le] at h estimate fixed
  rcases bit with h0|h1
  · constructor <;> intro <;> linarith
  · constructor <;> intro <;> linarith

/- Finite combinatorial part of the dense branch. Each i is a
   candidate word, and bad i j says it disagrees in position j. -/
variable (bad : I → J → Bool)

def misses (w : J → ℝ) (i : I) := ∑ j, if bad i j then w j else 0

def Weak := ∀ w : J → ℝ, (∀ j, 0 < w j) → ∃ i, misses bad w i ≤ (∑ j, w j) / 4

/- A failure of the weak bound lets one choose a test greedily by
   averaging. Each position kills a quarter of the remaining words. -/
omit [Fintype I] in
theorem prune [Nonempty J] (w : J → ℝ) (hw : ∀ j, 0 < w j)
    (fail : ∀ i, (∑ j, w j) / 4 < misses bad w i) (S : Finset I) :
    ∃ j, ((S.filter (fun i => bad i j = false)).card : ℝ) ≤ (3/4) * S.card := by
  let C := fun i j => if bad i j then 0 else w j
  have row : ∀ i, (∑ j, C i j) ≤ (3/4) * ∑ j, w j := by
    intro i
    have hid : (∑ j, C i j) + misses bad w i = ∑ j, w j := by
      unfold misses
      rw [← sum_add_distrib]
      exact sum_congr rfl fun j _ => by cases h : bad i j <;> simp [C, h]
    linarith [fail i]
  have col : ∀ j, (∑ i ∈ S, C i j) =
      ((S.filter (fun i => bad i j = false)).card : ℝ) * w j := by
    intro j
    rw [← nsmul_eq_mul, ← sum_const, sum_filter]
    exact sum_congr rfl fun i _ => by cases h : bad i j <;> simp [C, h]
  have total := sum_le_sum (s := S) (fun i _ => row i)
  rw [sum_comm, sum_const, nsmul_eq_mul] at total
  by_contra! big
  have lt : (3/4 : ℝ) * S.card * (∑ j, w j) < ∑ j, ∑ i ∈ S, C i j := by
    rw [mul_sum]
    exact sum_lt_sum_of_nonempty univ_nonempty fun j _ => by
      rw [col]
      exact mul_lt_mul_of_pos_right (big j) (hw j)
  linarith

theorem weak_of_tests [Nonempty J] (t : ℕ)
    (cover : ∀ L : List J, L.length = t → ∃ i, ∀ j ∈ L, bad i j = false)
    (few : (3/4 : ℝ)^t * Fintype.card I < 1) : Weak bad := by
  intro w hw
  by_contra! fail
  have aux (r : ℕ) : ∃ L : List J, L.length = r ∧
      ∃ S : Finset I, (S.card : ℝ) ≤ (3/4 : ℝ)^r * Fintype.card I ∧
        ∀ i, (∀ j ∈ L, bad i j = false) → i ∈ S := by
    induction r with
    | zero => exact ⟨[], rfl, univ, by simp, fun i _ => mem_univ i⟩
    | succ r ih =>
      obtain ⟨L, hl, S, hs, good⟩ := ih
      obtain ⟨j, hj⟩ := prune bad w hw fail S
      refine ⟨j :: L, by simp [hl], S.filter (fun i => bad i j = false), hj.trans ?_, ?_⟩
      · rw [pow_succ', mul_assoc]
        exact mul_le_mul_of_nonneg_left hs (by norm_num)
      · intro i hi
        exact mem_filter.mpr ⟨good i (fun z hz => hi z (by simp [hz])), hi j (by simp)⟩
  obtain ⟨L, hl, S, hs, good⟩ := aux t
  obtain ⟨i, hi⟩ := cover L hl
  have hpos : 1 ≤ (S.card : ℝ) := by
    exact_mod_cast card_pos.mpr (show S.Nonempty from ⟨i, good i hi⟩)
  exact (not_lt_of_ge hpos) (hs.trans_lt few)

def errors (L : List I) (j : J) := (L.filter (fun i => bad i j)).length

omit [Fintype I] in
theorem votes (weak : Weak bad) (r : ℕ) :
    ∃ L : List I, L.length = r ∧
      (∑ j, (2 : ℝ)^(errors bad L j)) ≤ (5/4)^r * Fintype.card J := by
  induction r with
  | zero => exact ⟨[], rfl, by simp [errors]⟩
  | succ r ih =>
    obtain ⟨L, hl, hb⟩ := ih
    let w := fun j => (2 : ℝ)^errors bad L j
    obtain ⟨i, hi⟩ := weak w (fun j => pow_pos (by norm_num) _)
    have hstep (j : J) : (2 : ℝ)^errors bad (i :: L) j =
        w j + (if bad i j then w j else 0) := by
      cases h : bad i j <;> simp [errors, w, h, pow_succ]
      ring
    refine ⟨i :: L, by simp [hl], ?_⟩
    simp_rw [hstep]
    rw [sum_add_distrib, pow_succ']
    change (∑ j, w j) + misses bad w i ≤ _
    change (∑ j, w j) ≤ _ at hb
    linarith

theorem majority [Nonempty J] (t r : ℕ)
    (cover : ∀ L : List J, L.length = t → ∃ i, ∀ j ∈ L, bad i j = false)
    (few : (3/4 : ℝ)^t * Fintype.card I < 1)
    (rounds : ((5/4 : ℝ)^r * Fintype.card J)^2 < 2^r) :
    ∃ L : List I, L.length = r ∧ ∀ j, 2 * errors bad L j < r := by
  obtain ⟨L, hl, ht⟩ := votes bad (weak_of_tests bad t cover few) r
  refine ⟨L, hl, fun j => ?_⟩
  have one := (single_le_sum (f := fun j => (2 : ℝ)^errors bad L j)
      (fun _ _ => by positivity) (mem_univ j)).trans ht
  have h := lt_of_le_of_lt (pow_le_pow_left₀ (by positivity) one 2) rounds
  rw [← pow_mul, Nat.mul_comm] at h
  exact (pow_lt_pow_iff_right₀ (by norm_num : (1 : ℝ) < 2)).mp h

#print axioms second_moment
#print axioms prune
#print axioms weak_of_tests
#print axioms votes
#print axioms majority
#print axioms sparse
end ChangedWords
