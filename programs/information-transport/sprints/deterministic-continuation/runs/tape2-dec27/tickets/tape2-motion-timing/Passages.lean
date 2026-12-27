import Std

/- Strict timing for a list of disjoint closed ranges of step indices.
   The pivot may be a stationary or a moving edit, or a step outside
   the selected periods. No decision about its direction of motion. -/
namespace StrictTiming

structure Period where
  start : Nat
  last : Nat
  valid : start ≤ last

def ordered (p q : Period) := p.last < q.start

def earlier (v : Nat) (ps : List Period) :=
  ps.filter (fun p => decide (p.last < v))

def later (v : Nat) (ps : List Period) :=
  ps.filter (fun p => decide (v < p.start))

theorem loseOne (v : Nat) (ps : List Period) (disjoint : ps.Pairwise ordered) :
    ps.length ≤ (earlier v ps).length + (later v ps).length + 1 := by
  induction ps with
  | nil => simp
  | cons p ps ih =>
    obtain ⟨all, tail⟩ := List.pairwise_cons.mp disjoint
    by_cases past : p.last < v
    · have future : ¬ v < p.start := by have := p.valid; omega
      have h := ih tail
      simp only [earlier, later] at *
      simp [past, future]
      omega
    · have keep : (ps.filter (fun q => decide (v < q.start))) = ps := by
        apply List.filter_eq_self.mpr
        intro q mem
        have h : p.last < q.start := all q mem
        exact decide_eq_true (by omega)
      rw [List.length_cons]
      have h : ps.length ≤ (later v (p :: ps)).length := by
        unfold later
        rw [List.filter_cons, keep]
        split <;> simp
      omega

/-- A single sublist works for every edge. Period quotas are numbers
    of distinct crossings on that edge within that period. -/
theorem chooseSide {E : Type} (ps : List Period) (v b : Nat)
    (disjoint : ps.Pairwise ordered) (count : E → Period → Nat)
    (quota : ∀ e p, p ∈ ps → b ≤ count e p) :
    ∃ good : List Period, good.Sublist ps ∧
    ((∀ p ∈ good, p.last < v) ∨ (∀ p ∈ good, v < p.start)) ∧
    ps.length / 2 ≤ good.length ∧
    ∀ e, (ps.length / 2) * b ≤ (good.map (count e)).sum := by
  have choose : ∃ good : List Period, good.Sublist ps ∧
      ((∀ p ∈ good, p.last < v) ∨ (∀ p ∈ good, v < p.start)) ∧
      ps.length / 2 ≤ good.length := by
    have loss := loseOne v ps disjoint
    by_cases h : ps.length / 2 ≤ (earlier v ps).length
    · refine ⟨earlier v ps, List.filter_sublist, Or.inl ?_, h⟩
      intro p mem
      exact of_decide_eq_true (List.mem_filter.mp mem).2
    · refine ⟨later v ps, List.filter_sublist, Or.inr ?_, by omega⟩
      intro p mem
      exact of_decide_eq_true (List.mem_filter.mp mem).2
  obtain ⟨good, sub, side, many⟩ := choose
  refine ⟨good, sub, side, many, ?_⟩
  intro e
  apply Nat.le_trans (Nat.mul_le_mul_right b many)
  have cost : ∀ p ∈ good, b ≤ count e p := fun p mem => quota e p (sub.subset mem)
  clear sub side many
  induction good with
  | nil => simp
  | cons p tail ih =>
    have hp := cost p (by simp)
    have ht := ih (fun q hq => cost q (List.mem_cons_of_mem _ hq))
    simp only [List.length_cons, List.map_cons, List.sum_cons, Nat.add_mul, Nat.one_mul]
    omega

/-- Keeping a common direction across disjoint blocks costs at most half. -/
theorem common {X : Type} (dir : X → Bool) (blocks : List X) :
    ∃ side : Bool, blocks.length ≤ 2 * (blocks.filter (fun x => dir x == side)).length := by
  have partition :
      (blocks.filter (fun x => dir x == true)).length +
      (blocks.filter (fun x => dir x == false)).length = blocks.length := by
    induction blocks with
    | nil => simp
    | cons x xs ih =>
      cases h : dir x <;> simp [h] at * <;> omega
  by_cases h : blocks.length ≤ 2 * (blocks.filter (fun x => dir x == true)).length
  · exact ⟨true, h⟩
  · exact ⟨false, by omega⟩

#print axioms loseOne
#print axioms chooseSide
#print axioms common
end StrictTiming
