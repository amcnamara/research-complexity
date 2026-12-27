import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Union
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! A check of the two nearby graphs and one comparison per overlapping pair.
All sets are of indices, so coincident sampled rectangles remain distinct. -/

namespace PowerCheck
open Finset
variable {I Z : Type} [DecidableEq I]

def remain (U A : Finset I) (N : I → Finset I) := U \ A.biUnion N

/-- Anchors may be taken from the whole eligible set S even after deletion. -/
theorem chooseAnchors (S U : Finset I) (N : I → Finset I) (cap : ℝ) (hc : 0 ≤ cap) :
    ∃ A ⊆ S, (A.card : ℝ) * cap ≤ U.card ∧
      ∀ i ∈ S, ((remain U A N ∩ N i).card : ℝ) ≤ cap := by
  induction U using Finset.strongInductionOn with
  | _ U ih =>
    by_cases done : ∀ i ∈ S, ((U ∩ N i).card : ℝ) ≤ cap
    · refine ⟨∅, empty_subset _, by simp, ?_⟩
      simpa [remain] using done
    push_neg at done
    obtain ⟨i,hi,big⟩ := done
    have pos : 0 < (U ∩ N i).card := by exact_mod_cast (hc.trans_lt big)
    obtain ⟨x,hx⟩ := card_pos.mp pos
    have dec : U \ N i ⊂ U :=
      ⟨sdiff_subset,fun h => (mem_sdiff.mp (h (mem_inter.mp hx).1)).2 (mem_inter.mp hx).2⟩
    obtain ⟨A,sub,bill,last⟩ := ih (U \ N i) dec
    refine ⟨insert i A,insert_subset hi sub,?_,?_⟩
    · have total : ((U \ N i).card : ℝ) + (U ∩ N i).card = U.card := by
        exact_mod_cast card_sdiff_add_card_inter U (N i)
      have size : ((insert i A).card : ℝ) ≤ A.card + 1 := by
        exact_mod_cast card_insert_le i A
      linarith only [total,big,bill,mul_le_mul_of_nonneg_right size hc]
    have eq : remain U (insert i A) N = remain (U \ N i) A N := by
      ext j
      simp [remain,biUnion_insert]
      tauto
    rw [eq]
    exact last

open scoped Classical
noncomputable section

/-- V deletes at observer threshold 0.18, D tests degree at 0.24. -/
def prune (U A : Finset I) (V D : I → Finset I) (cap : ℝ) :=
  (remain U A V).filter fun i => ((remain U A V ∩ D i).card : ℝ) ≤ cap

theorem protectedTile {U A : Finset I} {V D T E : I → Finset I} {i : I} {cap : ℝ}
    (nest : ∀ j, D j ⊆ T j ∧ T j ⊆ V j ∧ V j ⊆ E j)
    (hi : i ∈ U) (safe : i ∉ A.biUnion E)
    (low : ((remain U A T ∩ T i).card : ℝ) ≤ cap) :
    i ∈ prune U A V D cap := by
  apply mem_filter.mpr
  constructor
  · refine mem_sdiff.mpr ⟨hi,fun bad => safe ?_⟩
    obtain ⟨a,ha,h⟩ := mem_biUnion.mp bad
    exact mem_biUnion.mpr ⟨a,ha,(nest a).2.2 h⟩
  have sub : remain U A V ∩ D i ⊆ remain U A T ∩ T i := by
    intro j hj
    obtain ⟨surv,neigh⟩ := mem_inter.mp hj
    obtain ⟨orig,no⟩ := mem_sdiff.mp surv
    refine mem_inter.mpr ⟨mem_sdiff.mpr ⟨orig,fun bad => no ?_⟩,(nest i).1 neigh⟩
    obtain ⟨a,ha,h⟩ := mem_biUnion.mp bad
    exact mem_biUnion.mpr ⟨a,ha,(nest a).2.1 h⟩
  exact (Nat.cast_le.mpr (card_le_card sub)).trans low

/-- K is the kept list before comparisons. An overlap is witnessed by
one active question, independent of the final question passed to decode. -/
def survivors (K : Finset I) (touch : I → I → Prop) (label : I → Bool)
    (compare : I → I → Bool) :=
  K.filter fun i => ∀ j ∈ K, i ≠ j → touch i j → compare i j = label i

def switches (S : Finset I) (label : I → Bool) (base : Bool) :=
  S.filter fun i => label i ≠ base

def decode (M : Finset I) (base : Bool) (right : I → Z → Prop) (z : Z) :=
  if ∃ j ∈ M, right j z then !base else base

theorem shortReport {U A K : Finset I} {V D : I → Finset I} {cap : ℝ}
    (touch : I → I → Prop) (label : I → Bool) (compare : I → I → Bool)
    (kept : K ⊆ prune U A V D cap)
    (clash : ∀ i ∈ K, ∀ j ∈ K, label j ≠ label i → j ∈ D i)
    {i : I} (hi : i ∈ K) :
    ((switches (survivors K touch label compare) label (label i)).card : ℝ) ≤ cap := by
  have small := (mem_filter.mp (kept hi)).2
  refine le_trans (Nat.cast_le.mpr (card_le_card ?_)) small
  intro j hj
  obtain ⟨ok,opp⟩ := mem_filter.mp hj
  have jk := (mem_filter.mp ok).1
  exact mem_inter.mpr ⟨(mem_filter.mp (kept jk)).1,clash i hi j jk opp⟩

/-- No accuracy on a pair of false indices, and no accuracy at every
question in a common right side, is used. Only comparisons incident
to one true covering tile t are assumed correct. -/
theorem decode_correct {K : Finset I} {touch : I → I → Prop}
    {label : I → Bool} {compare : I → I → Bool} {right : I → Z → Prop}
    {t : I} {z : Z} {b : Bool} (base : Bool) (live : t ∈ K) (hit : right t z)
    (truth : label t = b)
    (overlap : ∀ j ∈ K, right j z → touch t j ∧ touch j t)
    (tested : ∀ j ∈ K, t ≠ j → touch t j → compare t j = b ∧ compare j t = b) :
    decode (switches (survivors K touch label compare) label base) base right z = b := by
  have good : t ∈ survivors K touch label compare := mem_filter.mpr
    ⟨live,fun j hj ne adj => (tested j hj ne adj).1.trans truth.symm⟩
  unfold decode
  split
  · rename_i use
    obtain ⟨j,other,contains⟩ := use
    obtain ⟨ok,diff⟩ := mem_filter.mp other
    obtain ⟨jk,cert⟩ := mem_filter.mp ok
    have eq : label j = b := by
      by_cases same : t = j
      · exact same ▸ truth
      have both := overlap j jk contains
      exact (cert t live (Ne.symm same) both.2).symm.trans (tested j jk same both.1).2
    rw [eq] at diff
    cases base <;> cases b <;> simp_all
  rename_i no
  by_contra wrong
  exact no ⟨t,mem_filter.mpr ⟨good,by rw [truth]; exact Ne.symm wrong⟩,hit⟩

#print axioms chooseAnchors
#print axioms protectedTile
#print axioms shortReport
#print axioms decode_correct
end
end PowerCheck
