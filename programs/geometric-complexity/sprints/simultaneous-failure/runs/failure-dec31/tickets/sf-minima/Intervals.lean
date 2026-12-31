import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Nat.Log
import Mathlib.Data.Finset.Card
import Mathlib.Data.Set.Lattice
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith

/-! Numerical implications of the joint minimum test on an interval of sum faces. -/
namespace MinimaIntervals
open Finset

def lengthAt (j p g : ℕ) := 2 + j + Nat.log 2 p - Nat.log 2 g

/-- The total dyadic mass charged at one target codimension. -/
theorem layer {G : Type*} (A : Finset G) (flags : G → ℕ) (p j : ℕ)
    (hp : 0 < p) (hpos : ∀ i ∈ A, 0 < flags i)
    (total : ∑ i ∈ A, flags i ≤ p) :
    (∑ i ∈ A, 1 / (2 : ℝ) ^ lengthAt j p (flags i)) ≤ 1 / (2 : ℝ) ^ (j + 1) := by
  have hp' : 0 < (p : ℝ) := by positivity
  calc
    _ ≤ ∑ i ∈ A, (flags i : ℝ) / ((2 : ℝ) ^ (j + 1) * p) := by
      refine sum_le_sum fun i hi => ?_
      have le := (single_le_sum (f := flags) (fun _ _ => Nat.zero_le _) hi).trans total
      have logle := Nat.log_mono_right (b := 2) le
      have hsum : j + 1 + (Nat.log 2 p + 1) =
          lengthAt j p (flags i) + Nat.log 2 (flags i) := by
        unfold lengthAt
        omega
      have h : 2 ^ (j+1) * p ≤ 2 ^ lengthAt j p (flags i) * flags i := by
        calc
          _ ≤ 2 ^ (j+1) * 2 ^ (Nat.log 2 p + 1) :=
            Nat.mul_le_mul_left _ (Nat.lt_pow_succ_log_self (by decide : 1 < 2) p).le
          _ = _ * 2 ^ Nat.log 2 (flags i) := by rw [← pow_add, hsum, pow_add]
          _ ≤ _ := Nat.mul_le_mul_left _ (Nat.pow_log_le_self 2 (hpos i hi).ne')
      rw [div_le_div_iff₀ (by positivity) (by positivity), one_mul, mul_comm (flags i : ℝ)]
      exact_mod_cast h
    _ ≤ (∑ i ∈ A, (flags i : ℝ)) / ((2 : ℝ) ^ (j + 1) * p) := by
      simp_rw [div_eq_mul_inv]
      rw [sum_mul]
    _ ≤ _ := by
      rw [div_le_div_iff₀ (by positivity) (by positivity), one_mul, mul_comm _ (2 ^ (j + 1) : ℝ)]
      exact mul_le_mul_of_nonneg_left (by exact_mod_cast total) (by positivity)

/-- Negative labels of a facet use at most m slots. The image face loses at
most e dimensions, the target at most d. The same allowance covers all
rank tests and the two copies of each bit position. -/
theorem interval {p g h e d j m a : ℕ} (he : 1 ≤ e) (hj : j ≤ d)
    (ha : a ≤ m) (hh : h ≤ g) (hg : g ≤ p) :
    let l := lengthAt j p g
    let v := 2 * e + d + (Nat.log 2 p - Nat.log 2 h)
    0 < l ∧ l ≤ v ∧ a + l + e ≤ m + 2 * v + 1 := by
  have := Nat.log_mono_right (b := 2) hh
  have ll := Nat.log_mono_right (b := 2) hg
  unfold lengthAt
  omega

/-- Accounting for both banks at a restriction keeping a smaller copy.
The last premise is the record inequality for the sum of the two quantities. -/
theorem records {n l v v' d d' e f k k' h a : ℕ}
    (row : a + v' ≤ v) (face : d' ≤ e) (target : d' ≤ f)
    (le : e ≤ d) (lf : f ≤ d) (lk : k' ≤ h) (lh : h ≤ k)
    (recbound : (v + 3*d + k) * n ≤
      (v' + 3*d' + k') * n + 3*l*(v + 3*d + k)) :
    (2*a + 2*(2*(d-e) + (d-f) + (k-h))) * n ≤ 6*l*(v + 3*d + k) := by
  have base : a + (2*(d-e) + (d-f) + (k-h)) + (v' + 3*d' + k') ≤
      v + 3*d + k := by omega
  have hle := Nat.mul_le_mul_right n base
  rw [Nat.add_mul] at hle
  have hsub := Nat.le_of_add_le_add_right
    ((hle.trans recbound).trans_eq (Nat.add_comm _ _))
  linarith only [hsub]

/-- Actual supports have a reverse incidence implication. An inequality
sum supported on coordinates tight at a point vanishes there. -/
theorem reverse_incidence {I : Type*} [Fintype I] (v s : I → ℝ)
    (zero : ∀ i, v i ≠ 0 → s i = 0) : ∑ i, v i * s i = 0 := by
  refine sum_eq_zero fun i _ => ?_
  by_cases hv : v i = 0
  · rw [hv, zero_mul]
  · rw [zero i hv, mul_zero]

/-- Root facet witnesses and reverse incidence already force order reflection. -/
theorem root_reflection {F I : Type*} [PartialOrder F] (L : F → Set I)
    (facet : F → Prop) (anti : Antitone L)
    (sep : ∀ X G, ¬ X ≤ G → ∃ H, facet H ∧ G ≤ H ∧ ¬ X ≤ H)
    (terms : ∀ H, facet H → ∃ s : Set I, s ⊆ L H ∧ ∀ X, s ⊆ L X → X ≤ H)
    (X G : F) : L G ⊆ L X ↔ X ≤ G := by
  refine ⟨fun h => ?_, fun h => anti h⟩
  by_contra bad
  obtain ⟨H, hf, hge, hbad⟩ := sep X G bad
  obtain ⟨s, hsub, tight⟩ := terms H hf
  exact hbad (tight X (hsub.trans ((anti hge).trans h)))

/-- Relative names give the same reflection at every parent. -/
theorem relative_incidence {F I : Type*} [PartialOrder F] (L : F → Set I)
    (emb : ∀ X G, L G ⊆ L X ↔ X ≤ G) {Y X G : F} (xy : X ≤ Y) :
    L G \ L Y ⊆ L X \ L Y ↔ X ≤ G := by
  rw [← emb X G]
  refine ⟨fun h i hi => ?_, fun h i hi => ⟨h hi.1, hi.2⟩⟩
  by_cases t : i ∈ L Y
  · exact (emb X Y).mpr xy t
  · exact (h ⟨hi, t⟩).1

/-- Column sets of a rectangle cover give the required embedding.
The separation premise is supplied by a facet missing a vertex of X. -/
theorem from_cover {F V I : Type*} [PartialOrder F] (vertices : F → Set V)
    (cols : I → Set V) (mono : Monotone vertices)
    (sep : ∀ X G, ¬ X ≤ G → ∃ v ∈ vertices X,
      ∃ i, v ∈ cols i ∧ Disjoint (vertices G) (cols i)) (X G : F) :
    {i | Disjoint (vertices G) (cols i)} ⊆
      {i | Disjoint (vertices X) (cols i)} ↔ X ≤ G := by
  refine ⟨fun sub => ?_, fun le _ hi => Disjoint.mono_left (mono le) hi⟩
  by_contra bad
  obtain ⟨v, hv, i, hi, dis⟩ := sep X G bad
  exact Set.disjoint_left.mp (sub (a := i) dis) hv hi

/-- A pulled-back strict chain from a common face to a facet leaves
enough unused positions in the interval for the rank estimate. -/
theorem chain_charge {I : Type*} [DecidableEq I] {k : ℕ} (f : ℕ → Finset I)
    (step : ∀ j < k, f (j + 1) ⊂ f j) (a b : Finset I)
    (low : a ⊆ f k) (high : f 0 ⊆ b) :
    (f k \ a).card + (k + 1) ≤ (b \ a).card + 1 := by
  have down : ∀ j ≤ k, f j ⊆ f 0 ∧ (f j).card + j ≤ (f 0).card := by
    intro j
    induction j with
    | zero => exact fun _ => ⟨Subset.rfl, by simp⟩
    | succ j ih =>
      intro le
      have ⟨sub, cnt⟩ := ih (by omega)
      have ss := step j le
      have lt := card_lt_card ss
      exact ⟨ss.1.trans sub, by omega⟩
  obtain ⟨sub, cnt⟩ := down k le_rfl
  rw [card_sdiff low, card_sdiff (low.trans (sub.trans high))]
  have small := card_le_card low
  have large := card_le_card high
  omega

/-- Union of all facet witnesses, then deletion of the shared set.
Use with either block. P f says that the tested face lies in facet f
or in its corresponding negative face. -/
theorem inherited_union {F I : Type*} (J : F → Set I) (P : F → Prop)
    (removed tight : Set I) (sub : removed ⊆ tight)
    (root : ∀ f, J f ⊆ tight ↔ P f) :
    ((⋃ f, J f) \ removed ⊆ tight \ removed) ↔ ∀ f, P f := by
  constructor
  · intro h f
    refine (root f).mp fun i hi => ?_
    by_cases t : i ∈ removed
    · exact sub t
    · exact (h ⟨Set.mem_iUnion.mpr ⟨f, hi⟩, t⟩).1
  · rintro h i ⟨hi, hn⟩
    obtain ⟨f, hf⟩ := Set.mem_iUnion.mp hi
    exact ⟨(root f).mpr (h f) hf, hn⟩

/-- A positive combination of root witnesses has precisely the union
of their supports outside the deleted slots. -/
theorem joint_support {F I : Type*} [Fintype F] (wt : F → ℝ)
    (v : F → I → ℝ) (del : I → Prop) [DecidablePred del]
    (hw : ∀ f, 0 < wt f) (hv : ∀ f i, 0 ≤ v f i) (i : I) :
    0 < (if del i then 0 else ∑ f, wt f * v f i) ↔
    (∃ f, 0 < v f i) ∧ ¬ del i := by
  by_cases h : del i
  · simp [h]
  rw [if_neg h, and_iff_left h]
  constructor
  · intro pos
    by_contra no
    have e : ∀ f, v f i = 0 := fun f =>
      le_antisymm (le_of_not_gt (fun p => no ⟨f, p⟩)) (hv f i)
    simp [e] at pos
  · rintro ⟨f, hf⟩
    exact lt_of_lt_of_le (mul_pos (hw f) hf)
      (single_le_sum (f := fun g => wt g * v g i)
        (fun g _ => mul_nonneg (hw g).le (hv g i)) (mem_univ f))

/-- For each retained negative column, the same weights still give
the required reading after deleting slots zero on that column. -/
theorem joint_reading {F I : Type*} [Fintype F] [Fintype I] (wt : F → ℝ)
    (v : F → I → ℝ) (del : I → Prop) [DecidablePred del] (s : I → ℝ)
    (value : F → ℝ) (readout : ∀ f, ∑ i, v f i * s i = value f)
    (hs : ∀ i, del i → s i = 0) :
    ∑ i, (if del i then 0 else ∑ f, wt f * v f i) * s i =
      ∑ f, wt f * value f := by
  calc
    _ = ∑ i, ∑ f, wt f * (v f i * s i) := by
      refine sum_congr rfl fun i _ => ?_
      by_cases h : del i
      · simp [hs i h]
      · simp only [if_neg h, sum_mul, mul_assoc]
    _ = _ := by
      rw [sum_comm]
      simp_rw [← mul_sum, readout]

#print axioms MinimaIntervals.layer
#print axioms MinimaIntervals.interval
#print axioms MinimaIntervals.records
#print axioms MinimaIntervals.reverse_incidence
#print axioms MinimaIntervals.root_reflection
#print axioms MinimaIntervals.relative_incidence
#print axioms MinimaIntervals.from_cover
#print axioms MinimaIntervals.chain_charge
#print axioms MinimaIntervals.inherited_union
#print axioms MinimaIntervals.joint_support
#print axioms MinimaIntervals.joint_reading
end MinimaIntervals
