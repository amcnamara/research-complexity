import Grid
import Mask

/-! Replay from a proposed exit. Adapted from Replay.lean of sb-layer-slack
at 8c61a8bf3b4c2cc637095175e7dee7a7086d6813. Include a witness that the
exit rank is present. None of the tests can see the masked bits. -/

namespace PartialRead.Paths
open Finset Slack
open scoped Classical
noncomputable section
variable {I V : Type} [DecidableEq I] {n L s : ℕ} (P : Paths n L s I V)

def outside (v w : V) (x y : I → Bool) : Prop := ∀ j, j ∉ P.cuts v w → x j = y j

private theorem first_move {v w : V} {x y : I → Bool} (F r : ℕ) (i : I)
    (same : P.outside v w x y) (hx : P.First F r x i v) : P.First F r y i v := by
  obtain ⟨here,holes,addr⟩ := P.prior x y i _ hx.lt hx.ok (by
    rw [hx.atV]
    exact fun j hj => same j fun hm => (mem_sdiff.mp hm).2 hj)
  refine ⟨hx.lt,(holes _ le_rfl).not.mpr hx.ok,(addr _ le_rfl).not.mpr hx.table,
    here.trans hx.atV,?_⟩
  intro u hu ok mod
  obtain ⟨a,ha,lo,hi⟩ := hx.first u hu ((holes _ hu.le).not.mp ok) mod
  exact ⟨a,(addr _ hi.le).mpr ha,lo,hi⟩

def yes (v w : V) (x : I → Bool) (i : I) : Prop :=
  ∃ y, P.outside v w x y ∧ P.rank w ∉ P.H y i ∧ P.visit y i (P.rank w) = w ∧ P.answer y i = true

theorem yes_actual (v w : V) (x : I → Bool) (i : I)
    (hw : P.rank w ≤ L) (ok : P.rank w ∉ P.H x i) (reached : P.visit x i (P.rank w) = w) :
    P.yes v w x i ↔ P.answer x i = true := by
  constructor
  · rintro ⟨y,out,hole,hy,ans⟩
    have eq := P.later x y i _ hw ok hole (reached.trans hy.symm) (fun j hj => out j (by
      rw [reached] at hj
      exact fun hm => hj (mem_sdiff.mp hm).1))
    exact eq.trans ans
  exact fun ans => ⟨x,fun _ _ => rfl,ok,reached,ans⟩

def predict (F r : ℕ) (v w : V) (x : I → Bool) (i : I) : Option Bool :=
  if P.First F r x i v ∧ i ∈ P.cuts v w then some (decide (P.yes v w x i)) else none

def menu (F r : ℕ) (v w : V) : Forecast I where
  mask := P.cuts v w
  guess := P.predict F r v w
  outside := fun x i hi => if_neg fun hh => hi hh.2
  stable := by
    intro x y same
    funext i
    have rev : P.outside v w y x := fun j hj => (same j hj).symm
    have hfirst : P.First F r x i v ↔ P.First F r y i v :=
      ⟨P.first_move F r i same, P.first_move F r i rev⟩
    have hyes : P.yes v w x i ↔ P.yes v w y i := by
      constructor
      · rintro ⟨z, hz, rest⟩
        exact ⟨z, fun j hj => (rev j hj).trans (hz j hj), rest⟩
      rintro ⟨z, hz, rest⟩
      exact ⟨z, fun j hj => (same j hj).trans (hz j hj), rest⟩
    simp only [predict, hfirst, hyes]

theorem replay (F r : ℕ) (v : V) (x : I → Bool) (i : I) :
    (P.menu F r v (P.leave x v)).guess x i =
      if P.hit F r x i v then some (P.answer x i) else none := by
  change P.predict _ _ _ _ _ _ = _
  by_cases h : P.hit F r x i v
  · rw [if_pos h, predict, if_pos (show P.First F r x i v ∧ i ∈ P.cuts v (P.leave x v) from h)]
    obtain ⟨_,le,ok,reach,_⟩ := h.1.exit
    have e := P.yes_actual v (P.leave x v) x i le ok reach
    simp [e]
  rw [if_neg h, predict,
    if_neg (show ¬(P.First F r x i v ∧ i ∈ P.cuts v (P.leave x v)) from h)]

def residual [Fintype V] (F r : ℕ) (x : I → Bool) (i : I) : ℝ :=
  if ¬ P.live x i ∧ ¬ P.assigned F r x i then gain (some (P.answer x i)) (x i) else 0

variable [Fintype I] [Fintype V]

theorem one_index (k r : ℕ) (hr : r < 2^(n-k)) (x : I → Bool) (i : I) :
    let F := 2^(n-k)
    gain (some (P.answer x i)) (x i) ≤ (if i ∈ P.good k x then (5:ℝ) else 0) +
      (if r ∈ (P.H x i).image (· % F) then 5 else 0) + P.residual F r x i +
      ∑ v ∈ P.grid F r, gain ((P.menu F r v (P.leave x v)).guess x i) (x i) := by
  intro F
  simp only [P.replay,residual]
  have cost : (0:ℝ) ≤ (if i ∈ P.good k x then 5 else 0) := by split <;> norm_num
  have loss : (0:ℝ) ≤ (if r ∈ (P.H x i).image (· % F) then 5 else 0) := by split <;> norm_num
  by_cases h : P.assigned F r x i
  · rw [if_neg (show ¬(¬ P.live x i ∧ ¬ P.assigned F r x i) from fun no => no.2 h)]
    obtain ⟨v,hv,hit⟩ := h
    rw [sum_eq_single_of_mem v hv,if_pos hit]
    · linarith
    intro w hw ne
    have no : ¬ P.hit F r x i w := fun hw' =>
      ne (unique (mem_filter.mp hw).2 (mem_filter.mp hv).2 hw' hit)
    rw [if_neg no]
    rfl
  rw [sum_eq_zero (fun v hv => by
    rw [if_neg (show ¬P.hit F r x i v from fun hh => h ⟨v,hv,hh⟩)]
    rfl)]
  by_cases live : P.live x i
  · rw [if_neg (show ¬(¬ P.live x i ∧ ¬ P.assigned F r x i) from fun no => no.1 live)]
    have cap : gain (some (P.answer x i)) (x i) ≤ 5 := by simp only [gain]; split <;> norm_num
    by_cases early : i ∈ P.good k x
    · rw [if_pos early]; linarith
    have hole := P.lost hr live (fun he => early (mem_filter.mpr ⟨mem_univ _,he⟩)) h
    rw [if_pos hole]
    linarith
  rw [if_pos (And.intro live h)]
  linarith

#print axioms replay
#print axioms one_index
end
end PartialRead.Paths
