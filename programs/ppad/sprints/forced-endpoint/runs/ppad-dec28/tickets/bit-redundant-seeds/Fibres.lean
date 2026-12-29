import Assembly
import Observation

/-! From a binary matrix condition to a discrepancy bound on existence
of an accepting name. Name sets need not be disjoint. -/
namespace Address
open Finset
open scoped Classical
noncomputable section
variable {I J L : Type} [DecidableEq I] [Fintype I] [Fintype J]

def event (test : L → Observation.Tree I) : Finset (I → Bool) :=
  univ.filter fun x => ∃ a, Observation.run (test a) x = true

def ratio (d s : ℕ) := 2 * Assembly.H s / ((d:ℝ)-s) * Real.sqrt (s*d)

theorem names (d s : ℕ) (hs : 0 < s) (hd : s < d)
    (R : J → Finset I) (v u : J → Bool)
    (rank : ∀ S : Finset I, S.card ≤ 2*d → full R S)
    (test : L → Observation.Tree I)
    (width : ∀ x a, Observation.run (test a) x = true →
      (Observation.seen (test a) x).card ≤ s) :
    |(∑ x ∈ event test, law R v x) - ∑ x ∈ event test, law R u x| ≤
      2 * ∑ j ∈ range s, (ratio d s) ^ (j+1) := by
  have sep (x : I → Bool) :
      ∃ S : Finset I, S.card ≤ s ∧ (x ∈ event test → ∀ y ∉ event test,
        ∃ i ∈ S, sign (x i) * sign (y i) = -1) := by
    by_cases hit : x ∈ event test
    · obtain ⟨a,ha⟩ := (mem_filter.mp hit).2
      refine ⟨Observation.seen (test a) x, width _ _ ha, ?_⟩
      intro _ y hy
      have h : ¬ ∀ i ∈ Observation.seen (test a) x, x i = y i := by
        intro same
        apply hy
        exact mem_filter.mpr ⟨mem_univ _,
          a, (Observation.stable _ _ _ same).1.symm.trans ha⟩
      obtain ⟨i,h'⟩ := not_forall.mp h
      obtain ⟨hi,ne⟩ := Classical.not_imp.mp h'
      refine ⟨i,hi,?_⟩
      cases a₁ : x i <;> cases a₂ : y i <;> simp [a₁,a₂,sign] at ne ⊢
    · exact ⟨∅,by simp,fun hx => False.elim (hit hx)⟩
  let sets (x) := Classical.choose (sep x)
  have good (x) := Classical.choose_spec (sep x)
  have sign₂ (x : I → Bool) (i : I) : sign (x i) * sign (x i) = 1 := by
    cases x i <;> norm_num [sign]
  have base := rank ∅ (by simp)
  exact Assembly.discrepancy d s hs hd (event test) (fun x i => sign (x i)) sign₂
    (law R v) (law R u) (nonnegative _ _) (normal _ _ base)
    (nonnegative _ _) (normal _ _ base)
    (fun t ne h => low _ _ _ ne (rank t h))
    (fun t ne h => low _ _ _ ne (rank t h))
    sets (fun x => (good x).1) (fun x => (good x).2)

theorem error (d s : ℕ) (hs : 0 < s) (hd : s < d)
    (small : ratio d s ≤ 1/100)
    (R : J → Finset I) (v u : J → Bool)
    (rank : ∀ S : Finset I, S.card ≤ 2*d → full R S)
    (test : L → Observation.Tree I)
    (width : ∀ x a, Observation.run (test a) x = true →
      (Observation.seen (test a) x).card ≤ s) :
    |(∑ x ∈ event test, law R v x) - ∑ x ∈ event test, law R u x| ≤ 1/48 := by
  refine (names d s hs hd R v u rank test width).trans (Assembly.small_error _ _ ?_ small)
  have den : 0 < (d:ℝ) - s := sub_pos.mpr (Nat.cast_lt.mpr hd)
  have h : 0 ≤ Assembly.H s := sum_nonneg fun i _ => by positivity
  unfold ratio
  positivity

omit [Fintype I] [Fintype J] in
/-- A nonzero row combination has a witness set of size w in one
field. Setup may have seen many other bits in other fields. -/
theorem after_setup (R : J → Finset I) (seen : Finset I) (w a d : ℕ)
    (room : a + 2*d ≤ w)
    (distance : ∀ U : Finset J, U ≠ ∅ → ∃ W : Finset I,
      w ≤ W.card ∧ (W ∩ seen).card < a ∧
      ∀ i ∈ W, (∏ j ∈ U, factor i (R j)) = -1) :
    ∀ S : Finset I, S.card ≤ 2*d → full (fun j => R j \ seen) S := by
  intro S small U ne
  obtain ⟨W,wide,cut,odd⟩ := distance U ne
  have h : ¬ W ⊆ (W ∩ seen) ∪ S := by
    intro sub
    have h₁ := card_le_card sub
    have h₂ := card_union_le (W ∩ seen) S
    omega
  obtain ⟨i,hi,out⟩ := not_subset.mp h
  have e : i ∉ S ∧ i ∉ seen := by
    simp only [mem_union,mem_inter,hi,true_and,not_or] at out
    exact out.symm
  refine ⟨i,e.1,?_⟩
  simp only [factor,mem_sdiff,e.2,not_false_eq_true,and_true]
  exact odd i hi

#print axioms after_setup
#print axioms names
#print axioms error
end
end Address
