import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Topology.Order.Compact
import Mathlib.Topology.Algebra.Monoid
import Mathlib.Topology.Algebra.Order.Field
import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/- An alternative split using a mass maximizer on a compact set.
   Every strict residual has a tight endpoint when the optimum is positive. -/
namespace MassReview
open Finset
noncomputable section
variable {I X : Type} [Fintype I] [DecidableEq I] [DecidableEq X]
variable (e : I → Finset X) (w : I → ℝ)

def mass (d : I → ℝ) := ∑ i, d i
def load (d : I → ℝ) (x : X) := ∑ i, if x ∈ e i then d i else 0
def feasible (s : ℕ) (d : I → ℝ) :=
  (∀ i, 0 ≤ d i ∧ d i ≤ w i) ∧ ∀ x, (s : ℝ) * load e d x ≤ mass d

omit [DecidableEq I] in
theorem attained (s : ℕ) (hw : ∀ i, 0 < w i) :
    ∃ d, feasible e w s d ∧ ∀ f, feasible e w s f → mass f ≤ mass d := by
  have cm : Continuous (mass (I := I)) := continuous_finset_sum _ fun i _ => continuous_apply i
  have cl (x : X) : Continuous (fun d => load e d x) := by
    unfold load
    apply continuous_finset_sum
    intro i _
    by_cases h : x ∈ e i
    · simp only [if_pos h]; exact continuous_apply i
    · simp only [if_neg h]; exact continuous_const
  have closed : IsClosed {d | ∀ x, (s : ℝ) * load e d x ≤ mass d} := by
    rw [Set.setOf_forall]
    exact isClosed_iInter fun x => isClosed_le (continuous_const.mul (cl x)) cm
  have eq : {d | feasible e w s d} =
      Set.Icc (0 : I → ℝ) w ∩ {d | ∀ x, (s : ℝ) * load e d x ≤ mass d} := by
    ext d
    change ((∀ i, 0 ≤ d i ∧ d i ≤ w i) ∧ _) ↔ ((0 ≤ d ∧ d ≤ w) ∧ _)
    exact and_congr (forall_and) Iff.rfl
  have compact : IsCompact {d | feasible e w s d} := by
    rw [eq]
    exact isCompact_Icc.inter_right closed
  have zero : feasible e w s 0 := by
    exact ⟨fun i => ⟨le_rfl,(hw i).le⟩,fun x => by simp [mass,load]⟩
  obtain ⟨d,hd,best⟩ := compact.exists_isMaxOn ⟨0,zero⟩ cm.continuousOn
  exact ⟨d,hd,fun _ h => best h⟩

def bump (d : I → ℝ) (i : I) (a : ℝ) (j : I) := d j + if j = i then a else 0

theorem raised (d : I → ℝ) (i : I) (a : ℝ) :
    mass (bump d i a) = mass d + a := by
  simp [mass, bump, sum_add_distrib]

theorem incident (d : I → ℝ) (i : I) (a : ℝ) (x : X) :
    load e (bump d i a) x = load e d x + if x ∈ e i then a else 0 := by
  unfold load
  simp only [← sum_filter]
  unfold bump
  simp [sum_add_distrib, ← sum_filter]

theorem tight {s : ℕ} (hs : 0 < s) (ne : ∀ i, (e i).Nonempty)
    (d : I → ℝ) (hd : feasible e w s d)
    (best : ∀ f, feasible e w s f → mass f ≤ mass d) (i : I) (gap : d i < w i) :
    ∃ x ∈ e i, (s : ℝ) * load e d x = mass d := by
  by_contra no
  have strict (x : X) (hx : x ∈ e i) : (s : ℝ) * load e d x < mass d :=
    (hd.2 x).lt_of_ne fun eq => no ⟨x,hx,eq⟩
  have pos : (0:ℝ) < s := by exact_mod_cast hs
  let room := fun x => mass d - (s : ℝ) * load e d x
  obtain ⟨x,hx,small⟩ := (e i).exists_min_image room (ne i)
  let a := min (w i - d i) (room x / s)
  have ha : 0 < a := lt_min (sub_pos.mpr gap) (div_pos (sub_pos.mpr (strict x hx)) pos)
  have cost : (s : ℝ) * a ≤ room x := by
    rw [mul_comm]
    exact (le_div_iff₀ pos).mp (min_le_right _ _)
  have ok : feasible e w s (bump d i a) := by
    constructor
    · intro j
      by_cases eq : j = i
      · subst j
        rw [bump, if_pos rfl]
        exact ⟨add_nonneg (hd.1 i).1 ha.le, by linarith [show a ≤ w i - d i from min_le_left _ _]⟩
      simpa [bump,eq] using hd.1 j
    intro v
    rw [raised,incident]
    by_cases mem : v ∈ e i
    · rw [if_pos mem,mul_add]
      have step : (s : ℝ) * a ≤ mass d - (s : ℝ) * load e d v := cost.trans (small v mem)
      linarith
    rw [if_neg mem, add_zero]
    exact (hd.2 v).trans (le_add_of_nonneg_right ha.le)
  have h := best _ ok
  rw [raised] at h
  linarith

def packing (S : Finset I) := ∀ x, (S.filter fun i => x ∈ e i).card ≤ 1

/-- A maximum packing has a union meeting every support. -/
theorem maximal (ne : ∀ i, (e i).Nonempty) :
    ∃ S, packing e S ∧ ∀ i, ∃ x ∈ e i, x ∈ S.biUnion e := by
  classical
  let choices := (univ : Finset (Finset I)).filter (packing e)
  have empty : (∅ : Finset I) ∈ choices := by
    simp [choices,packing]
  obtain ⟨S,hS,best⟩ := choices.exists_max_image Finset.card ⟨_,empty⟩
  have ok := (mem_filter.mp hS).2
  refine ⟨S,ok,?_⟩
  intro i
  by_contra no
  have hi : i ∉ S := by
    obtain ⟨x,hx⟩ := ne i
    exact fun h => no ⟨x,hx,mem_biUnion.mpr ⟨i,h,hx⟩⟩
  have add : insert i S ∈ choices := by
    refine mem_filter.mpr ⟨mem_univ _,?_⟩
    intro x
    rw [filter_insert]
    by_cases hx : x ∈ e i
    · have none : S.filter (fun j => x ∈ e j) = ∅ := by
        apply eq_empty_iff_forall_not_mem.mpr
        intro j hj
        obtain ⟨hj,mem⟩ := mem_filter.mp hj
        exact no ⟨x,hx,mem_biUnion.mpr ⟨j,hj,mem⟩⟩
      simp [hx,none]
    rw [if_neg hx]
    exact ok x
  have bad := best _ add
  rw [card_insert_of_not_mem hi] at bad
  omega

theorem smallPacking (s : ℕ) (hs : 0 < s) (hw : ∀ i, 0 < w i)
    (zero : ∀ f, feasible e w s f → mass f ≤ 0) (S : Finset I) (ok : packing e S) :
    S.card < s := by
  by_contra! large
  obtain ⟨i,hi,small⟩ := S.exists_min_image w (card_pos.mp (hs.trans_le large))
  let f := fun j => if j ∈ S then w i else 0
  have value : mass f = (S.card : ℝ) * w i := by
    simp [mass,f,← sum_filter]
  have legal : feasible e w s f := by
    constructor
    · intro j
      by_cases hj : j ∈ S
      · rw [show f j = w i from if_pos hj]
        exact ⟨(hw i).le,small j hj⟩
      rw [show f j = 0 from if_neg hj]
      exact ⟨le_rfl,(hw j).le⟩
    intro x
    have found : load e f x = ((S.filter fun j => x ∈ e j).card : ℝ) * w i := by
      unfold load f
      rw [← sum_filter, ← sum_filter]
      have same : (univ.filter fun j => x ∈ e j).filter (fun j => j ∈ S) =
          S.filter fun j => x ∈ e j := by ext; simp [and_comm]
      rw [same]
      simp
    rw [found,value,← mul_assoc]
    apply mul_le_mul_of_nonneg_right _ (hw i).le
    exact_mod_cast (Nat.mul_le_mul_left s (ok x)).trans ((Nat.mul_one _).le.trans large)
  have pos : 0 < (S.card : ℝ) := by exact_mod_cast hs.trans_le large
  exact (not_lt_of_ge (zero f legal)) (by rw [value]; exact mul_pos pos (hw i))

omit [DecidableEq I] in
theorem degrees (r : ℕ) (rank : ∀ i, (e i).card ≤ r) (d : I → ℝ)
    (nonneg : ∀ i, 0 ≤ d i) (A : Finset X) :
    ∑ x ∈ A, load e d x ≤ (r : ℝ) * mass d := by
  unfold load mass
  rw [sum_comm,mul_sum]
  apply sum_le_sum
  intro i _
  rw [← sum_filter,sum_const,nsmul_eq_mul]
  apply mul_le_mul_of_nonneg_right _ (nonneg i)
  exact_mod_cast (card_le_card (show (A.filter fun x => x ∈ e i) ⊆ e i from
    fun x hx => (mem_filter.mp hx).2)).trans (rank i)

/-- Split at any positive integer scale. Index just the positive terms.
    This includes the case of an empty type of terms. -/
theorem split (r s : ℕ) (hs : 0 < s) (hw : ∀ i, 0 < w i)
    (ne : ∀ i, (e i).Nonempty) (rank : ∀ i, (e i).card ≤ r) :
    ∃ d A, feasible e w s d ∧ A ⊆ univ.biUnion e ∧ A.card ≤ r*s ∧
      (∀ i, d i < w i → ∃ x ∈ e i, x ∈ A) := by
  obtain ⟨d,hd,best⟩ := attained e w s hw
  by_cases pos : 0 < mass d
  · let A := (univ.biUnion e).filter fun x => (s : ℝ) * load e d x = mass d
    refine ⟨d,A,hd,filter_subset _ _,?_,?_⟩
    · have bound := degrees e r rank d (fun i => (hd.1 i).1) A
      have h : (A.card : ℝ) * mass d ≤ ((r : ℝ) * s) * mass d := by
        calc
          _ = ∑ _ ∈ A, mass d := by simp
          _ = ∑ x ∈ A, (s : ℝ) * load e d x :=
            sum_congr rfl fun _ hx => (mem_filter.mp hx).2.symm
          _ ≤ _ := by
            rw [← mul_sum]
            exact (mul_le_mul_of_nonneg_left bound (Nat.cast_nonneg s)).trans (le_of_eq (by ring))
      exact_mod_cast le_of_mul_le_mul_right h pos
    · intro i hi
      obtain ⟨x,hx,h⟩ := tight e w hs ne d hd best i hi
      exact ⟨x,hx,mem_filter.mpr ⟨mem_biUnion.mpr ⟨i,mem_univ _,hx⟩,h⟩⟩
  obtain ⟨S,hS,cover⟩ := maximal e ne
  have count := smallPacking e w s hs hw (fun f hf => (best f hf).trans (le_of_not_gt pos)) S hS
  refine ⟨d,S.biUnion e,hd,?_,?_,fun i _ => cover i⟩
  · intro x hx
    obtain ⟨i,_,hi⟩ := mem_biUnion.mp hx
    exact mem_biUnion.mpr ⟨i,mem_univ _,hi⟩
  exact card_biUnion_le.trans ((sum_le_sum fun i _ => rank i).trans
    (by simpa [mul_comm] using Nat.mul_le_mul_right r count.le))

#print axioms attained
#print axioms raised
#print axioms incident
#print axioms tight
#print axioms maximal
#print axioms smallPacking
#print axioms degrees
#print axioms split
end
end MassReview
