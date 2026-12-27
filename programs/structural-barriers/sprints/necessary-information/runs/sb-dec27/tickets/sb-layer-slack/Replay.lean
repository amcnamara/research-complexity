import Phase
import Mask

/-! A proposed exit gives one prediction rule depending only on
the complement of its mask. Its value at the actual exit is exact
replay of the program, even on incorrectly answered coordinates. -/

namespace Slack.Program
open Finset
open scoped Classical
noncomputable section
variable {I V : Type} [DecidableEq I] {n L : ℕ} (P : Program n L I V)

def outside (v w : V) (x y : I → Bool) : Prop := ∀ j, j ∉ P.cuts v w → x j = y j

private theorem first_move {v w : V} {x y : I → Bool} (r : ℕ) (i : I)
    (same : P.outside v w x y) (hx : P.first r x i v) : P.first r y i v := by
  have follow : ∀ t ≤ P.rank v, P.path x i t = P.path y i t := by
    refine P.pref hx.1.le ?_
    rw [hx.2.1]
    exact fun j hj => same j fun hm => (mem_sdiff.mp hm).2 hj
  refine ⟨hx.1, (follow _ le_rfl).symm.trans hx.2.1, ?_⟩
  intro u hu hg
  obtain ⟨a, ha, lo, hi⟩ := hx.2.2 u hu hg
  obtain ⟨ar, hw⟩ := mem_filter.mp ha
  rw [follow _ hi.le] at hw
  exact ⟨a, mem_filter.mpr ⟨ar,hw⟩,lo,hi⟩

/-- Use any consistent completion that reaches w. A true continuation
is a certificate for a true prediction. For the selected exit there is
a consistent completion and all such continuations agree. -/
def yes (v w : V) (x : I → Bool) (i : I) : Prop :=
  ∃ y, P.outside v w x y ∧ P.path y i (P.rank w) = w ∧ P.answer y i = true

theorem yes_actual (v w : V) (x : I → Bool) (i : I)
    (hw : P.rank w ≤ L) (reached : P.path x i (P.rank w) = w) :
    P.yes v w x i ↔ P.answer x i = true := by
  constructor
  · rintro ⟨y, out, hy, ans⟩
    have eq := P.suff hw (reached.trans hy.symm) (fun j hj => out j (by
      rw [reached] at hj
      exact fun hm => hj (mem_sdiff.mp hm).1))
    exact eq.trans ans
  exact fun ans => ⟨x, fun _ _ => rfl, reached, ans⟩

def predict (r : ℕ) (v w : V) (x : I → Bool) (i : I) : Option Bool :=
  if P.first r x i v ∧ i ∈ P.cuts v w then some (decide (P.yes v w x i)) else none

def menu (r : ℕ) (v w : V) : Forecast I where
  mask := P.cuts v w
  guess := P.predict r v w
  outside := fun x i hi => if_neg fun hh => hi hh.2
  stable := by
    intro x y same
    funext i
    have rev : P.outside v w y x := fun j hj => (same j hj).symm
    have hfirst : P.first r x i v ↔ P.first r y i v :=
      ⟨P.first_move r i same, P.first_move r i rev⟩
    have hyes : P.yes v w x i ↔ P.yes v w y i := by
      constructor
      · rintro ⟨z, hz, rest⟩
        exact ⟨z, fun j hj => (rev j hj).trans (hz j hj), rest⟩
      rintro ⟨z, hz, rest⟩
      exact ⟨z, fun j hj => (same j hj).trans (hz j hj), rest⟩
    simp only [predict, hfirst, hyes]

theorem replay (r : ℕ) (v : V) (x : I → Bool) (i : I) :
    (P.menu r v (P.leave x v)).guess x i =
      if P.hit r x i v then some (P.answer x i) else none := by
  change P.predict _ _ _ _ _ = _
  by_cases h : P.hit r x i v
  · rw [if_pos h, predict, if_pos (show P.first r x i v ∧ i ∈ P.cuts v (P.leave x v) from h)]
    have seg := P.segment x i (P.rank v) h.1.1.le
    dsimp only at seg
    rw [h.1.2.1] at seg
    have rank := P.ranked x i _ seg.1
    rw [← seg.2.1] at rank
    have e := P.yes_actual v (P.leave x v) x i (rank.trans_le seg.1)
      (by rw [rank, ← seg.2.1])
    simp [e]
  rw [if_neg h, predict, if_neg (show ¬(P.first r x i v ∧ i ∈ P.cuts v (P.leave x v)) from h)]

variable [Fintype I] [Fintype V]

theorem one_index (r : ℕ) (x : I → Bool) (i : I) :
    gain (some (P.answer x i)) (x i) ≤ (if i ∈ P.early r x then (5:ℝ) else 0) +
      ∑ v ∈ P.grid r, gain ((P.menu r v (P.leave x v)).guess x i) (x i) := by
  simp only [P.replay]
  by_cases h : ∃ v ∈ P.grid r, P.hit r x i v
  · have hn : i ∉ P.early r x := fun hm => (mem_filter.mp hm).2 h
    obtain ⟨v, hv, hit⟩ := h
    rw [if_neg hn, zero_add, sum_eq_single_of_mem v hv, if_pos hit]
    intro w hw ne
    have no : ¬P.hit r x i w := fun hw' => ne (P.unique r x i w v
      (mem_filter.mp hw).2 (mem_filter.mp hv).2 hw' hit)
    rw [if_neg no]
    rfl
  have hi : i ∈ P.early r x := mem_filter.mpr ⟨mem_univ _,h⟩
  rw [if_pos hi, sum_eq_zero (fun v hv => by
    rw [if_neg (show ¬P.hit r x i v from fun hh => h ⟨v,hv,hh⟩)]
    rfl)]
  simp only [gain]
  split <;> norm_num

theorem split_score (r : ℕ) (x : I → Bool) :
    (∑ i, gain (some (P.answer x i)) (x i)) ≤
      (P.early r x).card * (5:ℝ) +
      ∑ v ∈ P.grid r, (P.menu r v (P.leave x v)).score x := by
  have row := sum_le_sum (s := univ) fun i _ => P.one_index r x i
  rw [sum_add_distrib, ← sum_filter, sum_const, nsmul_eq_mul,
    sum_comm (s := univ) (t := P.grid r)] at row
  simpa only [show univ.filter (fun i => i ∈ P.early r x) = P.early r x by ext; simp]
    using row

#print axioms replay
#print axioms split_score
end
end Slack.Program
