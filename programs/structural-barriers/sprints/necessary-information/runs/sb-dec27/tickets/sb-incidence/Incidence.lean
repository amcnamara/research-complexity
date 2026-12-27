import Mathlib.Data.Real.Archimedean
import Mathlib.Algebra.Order.Floor.Semiring
import Mathlib.Algebra.Order.Ring.Pow
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fin.Tuple.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Incidences on a tree of overlapping sets. Each label is a tuple of indices. -/
namespace BatchIncidence
open Finset
noncomputable section
variable {U I : Type*}


section Paths
variable (child : Finset U → I → Finset U)

def walk : (k : ℕ) → Finset U → (Fin k → I) → Finset U
  | 0, W, _ => W
  | k+1, W, p => walk k (child W (p 0)) (Fin.tail p)

/-- Uniform bound on individual leaf sizes, including padding. -/
theorem small (T : ℝ) (hT : 0 ≤ T)
    (step : ∀ W i, ((child W i).card : ℝ) ≤ max T (3/4 * W.card))
    (k : ℕ) (W : Finset U) (p : Fin k → I) :
    ((walk child k W p).card : ℝ) ≤ max T ((3/4)^k * W.card) := by
  induction k generalizing W with
  | zero => simp [walk]
  | succ k ih =>
    rw [walk]
    apply (ih _ _).trans
    refine max_le (le_max_left _ _) ?_
    have a : (0:ℝ) ≤ 3/4 := by norm_num
    apply (mul_le_mul_of_nonneg_left (step W (p 0)) (pow_nonneg a k)).trans
    rw [mul_max_of_nonneg _ _ (pow_nonneg a k), pow_succ, mul_assoc]
    exact max_le_max (mul_le_of_le_one_left hT
      (pow_le_one₀ a (by norm_num))) le_rfl

variable [Fintype I]

/-- Sum over paths, even when many paths have exactly the same live set. -/
theorem iterate (f : Finset U → ℝ) (q : ℝ) (hq : 0 ≤ q)
    (step : ∀ W, (∑ i, f (child W i)) ≤ q * f W)
    (k : ℕ) (W : Finset U) :
    (∑ p : Fin k → I, f (walk child k W p)) ≤ q^k * f W := by
  induction k generalizing W with
  | zero => simp [walk]
  | succ k ih =>
    rw [← (Fin.consEquiv (fun _ : Fin (k+1) => I)).sum_comp
      (fun p => f (walk child (k+1) W p)), Fintype.sum_prod_type]
    simp only [Fin.consEquiv_apply, walk, Fin.cons_zero, Fin.tail_cons]
    calc
      _ ≤ ∑ i, q^k * f (child W i) := sum_le_sum fun i _ => ih _
      _ ≤ _ := by
        rw [← mul_sum, pow_succ, mul_assoc]
        exact mul_le_mul_of_nonneg_left (step W) (pow_nonneg hq k)

/-- Equation (4) from the total one-step incidence bound. -/
theorem mass (q δ : ℝ) (hq : 0 ≤ q) (hd : δ ≤ 1)
    (step : ∀ W, (1-δ)*q*W.card ≤ ∑ i, ((child W i).card : ℝ))
    (k : ℕ) (W : Finset U) :
    (1-k*δ) * q^k * W.card ≤
      ∑ p : Fin k → I, ((walk child k W p).card : ℝ) := by
  have below : ∀ W, (∑ i, -((child W i).card : ℝ)) ≤ (1-δ)*q*(-(W.card : ℝ)) := by
    intro W
    rw [sum_neg_distrib, mul_neg]
    exact neg_le_neg (step W)
  have hc := iterate child (fun V => -(V.card : ℝ)) ((1-δ)*q)
    (mul_nonneg (sub_nonneg.mpr hd) hq) below k W
  simp only [sum_neg_distrib, mul_neg, neg_le_neg_iff, mul_pow] at hc
  apply le_trans _ hc
  have bern : 1 - k*δ ≤ (1-δ)^k := by
    simpa only [mul_neg, ← sub_eq_add_neg] using
      one_add_mul_le_pow (show -2 ≤ -δ by linarith) k
  exact mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_right bern (pow_nonneg hq k)) (Nat.cast_nonneg _)

variable [DecidableEq U]
def hit (S W : Finset U) : ℝ := if (S ∩ W).Nonempty then 1 else 0

/-- The local branching hypothesis concerns the original request S everywhere. -/
theorem touched (q : ℝ) (hq : 0 ≤ q) (S : Finset U)
    (step : ∀ W, (∑ i, hit S (child W i)) ≤ q * hit S W)
    (k : ℕ) (W : Finset U) :
    ((univ.filter fun p : Fin k → I => (S ∩ walk child k W p).Nonempty).card : ℝ)
      ≤ q^k := by
  have hc := iterate child (hit S) q hq step k W
  simp only [hit, sum_boole] at hc
  apply hc.trans
  exact mul_le_of_le_one_right (pow_nonneg hq _) (by split <;> norm_num)

end Paths

section Trim
variable [Fintype U] [DecidableEq U] [Fintype I]

def labels (leaf : I → Finset U) (u : U) : Finset I :=
  univ.filter (fun i => u ∈ leaf i)

/-- Count pairs of a row and a full path in either order. -/
theorem by_rows (leaf : I → Finset U) :
    (∑ u, ((labels leaf u).card : ℝ)) = ∑ i, ((leaf i).card : ℝ) := by
  have flat : ∀ i, (∑ u, if u ∈ leaf i then (1 : ℝ) else 0) = (leaf i).card := by
    intro i
    rw [sum_boole]
    simp
  simp only [labels, ← sum_boole]
  rw [sum_comm]
  exact sum_congr rfl fun i _ => flat i

omit [Fintype I] in
/-- One deterministic exceptional set, with the threshold rounded up. -/
theorem discard (B : U → Finset I) (N τ : ℝ) (hN : 0 < N) (hτ : 0 < τ)
    (cap : ∀ u, ((B u).card : ℝ) ≤ N)
    (many : (1-τ^2) * N * Fintype.card U ≤ ∑ u, ((B u).card : ℝ)) :
    ∃ Z : Finset U, ∃ A : U → Finset I,
      (Z.card : ℝ) ≤ τ * Fintype.card U ∧
      (∀ u, A u ⊆ B u) ∧ (∀ u ∈ Z, A u = ∅) ∧
      ∀ u ∉ Z, (A u).card = ⌈(1-τ)*N⌉₊ := by
  let t := ⌈(1-τ)*N⌉₊
  let Z := univ.filter (fun u => (B u).card < t)
  have bound : (Z.card : ℝ) ≤ τ * Fintype.card U := by
    apply le_of_mul_le_mul_right _ (mul_pos hτ hN)
    calc
      _ = ∑ _u ∈ Z, τ * N := by rw [sum_const, nsmul_eq_mul]
      _ ≤ ∑ u ∈ Z, (N - (B u).card) := by
        apply sum_le_sum
        intro u hu
        have hlt : (B u).card < ⌈(1-τ)*N⌉₊ := (mem_filter.mp hu).2
        have hreal : ((B u).card : ℝ) < (1-τ)*N :=
          lt_of_not_ge fun h => (not_le_of_gt hlt) (Nat.ceil_le.mpr h)
        linarith
      _ ≤ ∑ u, (N - (B u).card) :=
        sum_le_univ_sum_of_nonneg fun u => sub_nonneg.mpr (cap u)
      _ ≤ _ := by
        rw [sum_sub_distrib, sum_const, card_univ, nsmul_eq_mul]
        linarith
  have chooseRow (u : U) : ∃ a : Finset I, a ⊆ B u ∧
      (u ∈ Z → a = ∅) ∧ (u ∉ Z → a.card = t) := by
    by_cases hu : u ∈ Z
    · exact ⟨∅, empty_subset _, fun _ => rfl, fun h => (h hu).elim⟩
    · have ok : t ≤ (B u).card :=
        le_of_not_gt fun h => hu (mem_filter.mpr ⟨mem_univ _, h⟩)
      obtain ⟨a, hs, ha⟩ := exists_subset_card_eq ok
      exact ⟨a, hs, fun h => (hu h).elim, fun _ => ha⟩
  exact ⟨Z, fun u => (chooseRow u).choose, bound,
    fun u => (chooseRow u).choose_spec.1,
    fun u => (chooseRow u).choose_spec.2.1, fun u => (chooseRow u).choose_spec.2.2⟩

end Trim

section Local
variable [Fintype I]

/-- Local estimate (3). The first two resource inequalities are separate
consequences of (2) after counting raw incidences and using β ≥ ε.
It suffices to keep every column with frequency at most 3/4. -/
theorem pruned (raw kept : I → Finset U) (f : I → ℝ)
    (m h q d L ε δ : ℝ) (hm : 0 ≤ m) (hl : 0 ≤ L) (he : 0 < ε)
    (hd : d ≤ 5/8) (size : ε^2*h ≤ m) (half : h ≤ 2*q)
    (rate : δ*ε^2*h = 514*L) (nonneg : 0 ≤ δ)
    (deficit : q*m - (∑ i, ((raw i).card : ℝ)) ≤ h*L)
    (variance : ε^2 * (∑ i, (f i-d)^2) ≤ 4*L)
    (sub : ∀ i, ((raw i).card : ℝ) ≤ m)
    (ok : ∀ i, f i ≤ 3/4 → kept i = raw i) :
    (1-δ)*q*m ≤ ∑ i, ((kept i).card : ℝ) := by
  have point (i : I) :
      ((raw i).card : ℝ) - (kept i).card ≤ 64*m*(f i-d)^2 := by
    by_cases good : f i ≤ 3/4
    · rw [ok i good, sub_self]
      exact mul_nonneg (mul_nonneg (by norm_num) hm) (sq_nonneg _)
    · have gap : 1 ≤ 64*(f i-d)^2 := by
        nlinarith [sq_nonneg (f i-d-1/8)]
      have hn : 0 ≤ ((kept i).card : ℝ) := Nat.cast_nonneg _
      linarith [sub i, mul_le_mul_of_nonneg_left gap hm]
  have lost := sum_le_sum (s := univ) (fun i _ => point i)
  rw [sum_sub_distrib, ← mul_sum] at lost
  have pay : 257*L ≤ δ*ε^2*q := by
    linarith only [rate, mul_le_mul_of_nonneg_left half (mul_nonneg nonneg (sq_nonneg ε))]
  apply le_of_mul_le_mul_left _ (pow_pos he 2)
  linarith only [mul_le_mul_of_nonneg_left deficit (sq_nonneg ε),
    mul_le_mul_of_nonneg_left lost (sq_nonneg ε),
    mul_le_mul_of_nonneg_right size hl, mul_le_mul_of_nonneg_left variance hm,
    mul_le_mul_of_nonneg_right pay hm]

variable [DecidableEq I] [DecidableEq U]

/-- A batch may be restricted to an arbitrary live set. Only the union
for the original batch is assumed small. -/
theorem from_union (S W : Finset U) (P : U → Finset I)
    (kept : I → Finset U) (q : ℝ) (cap : ((S.biUnion P).card : ℝ) ≤ q)
    (sub : ∀ i u, u ∈ kept i → u ∈ W ∧ i ∈ P u) :
    (∑ i, hit S (kept i)) ≤ q * hit S W := by
  simp only [hit, sum_boole]
  by_cases meets : (S ∩ W).Nonempty
  · rw [if_pos meets, mul_one]
    apply le_trans _ cap
    apply Nat.cast_le.mpr
    apply card_le_card
    intro i hi
    obtain ⟨u, hu⟩ := (mem_filter.mp hi).2
    exact mem_biUnion.mpr ⟨u, (mem_inter.mp hu).1, (sub i u (mem_inter.mp hu).2).2⟩
  · have emp : univ.filter (fun i => (S ∩ kept i).Nonempty) = ∅ := by
      apply eq_empty_of_forall_not_mem
      intro i hi
      obtain ⟨u, hu⟩ := (mem_filter.mp hi).2
      exact meets ⟨u, mem_inter.mpr ⟨(mem_inter.mp hu).1, (sub i u (mem_inter.mp hu).2).1⟩⟩
    rw [if_neg meets, mul_zero, emp]
    simp

end Local

variable [Fintype U] [DecidableEq U] [Fintype I] [DecidableEq I]

/-- Finite conversion from local data. Use a fixed child map for each live set.
The label type distinguishes every index path. Deleted rows carry empty sets. -/
theorem extract (child : Finset U → I → Finset U) (H : Finset U → Prop)
    (single : ∀ u, H {u}) (k : ℕ) (q δ T τ : ℝ)
    (hq : 0 < q) (hd : δ ≤ 1) (ht : 0 < τ) (ht' : τ < 1)
    (loss : k*δ ≤ τ^2) (depth : (3/4 : ℝ)^k * Fintype.card U ≤ T)
    (shrink : ∀ W i, ((child W i).card : ℝ) ≤ max T (3/4 * W.card))
    (keep : ∀ W, (1-δ)*q*W.card ≤ ∑ i, ((child W i).card : ℝ))
    (branch : ∀ S, H S → ∀ W, (∑ i, hit S (child W i)) ≤ q * hit S W) :
    0 < ⌈(1-τ)*q^k⌉₊ ∧
    ∃ Z : Finset U, ∃ A : U → Finset (Fin k → I),
      (Z.card : ℝ) ≤ τ * Fintype.card U ∧
      (∀ u ∈ Z, A u = ∅) ∧
      (∀ u ∉ Z, (A u).card = ⌈(1-τ)*q^k⌉₊) ∧
      (∀ p, ((univ.filter (fun u => p ∈ A u)).card : ℝ) ≤ T) ∧
      (∀ S, H S → ((S.biUnion A).card : ℝ) ≤ q^k) := by
  let leaf := walk child k univ
  have hp := pow_pos hq k
  have count (S : Finset U) (hs : H S) :
      ((univ.filter fun p => (S ∩ leaf p).Nonempty).card : ℝ) ≤ q^k :=
    touched child q hq.le S (branch S hs) k univ
  have one (u : U) : ((labels leaf u).card : ℝ) ≤ q^k := by
    have eq : labels leaf u = univ.filter fun p => ({u} ∩ leaf p).Nonempty := by
      ext p
      simp [labels, Finset.Nonempty]
    rw [eq]
    exact count {u} (single u)
  have many : (1-τ^2)*q^k*Fintype.card U ≤ ∑ u, ((labels leaf u).card : ℝ) := by
    rw [by_rows, ← card_univ]
    apply le_trans _ (mass child q δ hq.le hd keep k univ)
    exact mul_le_mul_of_nonneg_right
      (mul_le_mul_of_nonneg_right (sub_le_sub_left loss 1) hp.le) (Nat.cast_nonneg _)
  obtain ⟨Z,A,hZ,sub,empty,eq⟩ := discard (labels leaf) _ τ hp ht one many
  refine ⟨Nat.ceil_pos.mpr (mul_pos (sub_pos.mpr ht') hp), Z, A, hZ, empty, eq, ?_, ?_⟩
  · intro p
    have hs : univ.filter (fun u => p ∈ A u) ⊆ leaf p := by
      intro u hu
      exact (mem_filter.mp (sub u (mem_filter.mp hu).2)).2
    have hT : 0 ≤ T :=
      le_trans (mul_nonneg (pow_nonneg (by norm_num) _) (Nat.cast_nonneg _)) depth
    apply (Nat.cast_le.mpr (card_le_card hs)).trans
    apply (small child T hT shrink k univ p).trans
    rw [card_univ]
    exact max_le le_rfl depth
  · intro S hs
    apply le_trans _ (count S hs)
    apply Nat.cast_le.mpr
    apply card_le_card
    intro p h
    obtain ⟨u,hu,ha⟩ := mem_biUnion.mp h
    have hw : u ∈ leaf p := (mem_filter.mp (sub u ha)).2
    exact mem_filter.mpr ⟨mem_univ _, u, mem_inter.mpr ⟨hu,hw⟩⟩

#print axioms pruned
#print axioms from_union
#print axioms small
#print axioms iterate
#print axioms mass
#print axioms touched
#print axioms by_rows
#print axioms discard
#print axioms extract
end
end BatchIncidence
