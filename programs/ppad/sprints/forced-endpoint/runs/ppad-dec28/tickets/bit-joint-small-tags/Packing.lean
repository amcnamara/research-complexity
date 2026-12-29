import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Powerset

/-! Finite thinning and covering steps for the companion argument. -/
namespace JointPacking
open Finset
variable {I : Type} {d m : ℕ}

def Independent (rel : I → I → Prop) (s : Finset I) :=
  ∀ i ∈ s, ∀ j ∈ s, i ≠ j → ¬ rel i j

-- Each nonempty induced subgraph has a small closed neighbourhood.
theorem thin (rel : I → I → Prop) (s : Finset I)
    (low : ∀ u ⊆ s, u.Nonempty → ∃ x ∈ u, ∃ b : Finset I, x ∈ b ∧ b.card ≤ d ∧
      ∀ y ∈ u, y ∉ b → ¬ rel x y ∧ ¬ rel y x) :
    ∃ t ⊆ s, Independent rel t ∧ s.card ≤ t.card * d := by
  classical
  induction s using Finset.strongInductionOn with
  | _ s ih =>
    by_cases hs : s.Nonempty
    · obtain ⟨x, hx, b, hb, hbd, far⟩ := low s (Subset.refl _) hs
      have out : x ∉ s \ b := fun h => (mem_sdiff.mp h).2 hb
      have smaller : s \ b ⊂ s := ⟨sdiff_subset, fun h => out (h hx)⟩
      obtain ⟨t, ht, free, size⟩ := ih (s \ b) smaller
        (fun u hu => low u (Subset.trans hu sdiff_subset))
      have other (i : I) (hi : i ∈ t) := mem_sdiff.mp (ht hi)
      refine ⟨insert x t, insert_subset hx (Subset.trans ht sdiff_subset), ?_, ?_⟩
      · intro i hi' j hj' ne
        rcases mem_insert.mp hi' with rfl|hi <;> rcases mem_insert.mp hj' with rfl|hj
        · exact (ne rfl).elim
        · exact (far j (other j hj).1 (other j hj).2).1
        · exact (far i (other i hi).1 (other i hi).2).2
        · exact free i hi j hj ne
      · rw [card_insert_of_not_mem (fun h => out (ht h)), Nat.succ_mul]
        calc
          _ ≤ (s ∪ b).card := card_le_card subset_union_left
          _ = _ := (card_sdiff_add_card s b).symm
          _ ≤ _ := Nat.add_le_add size hbd
    · rw [not_nonempty_iff_eq_empty.mp hs]
      exact ⟨∅, Subset.refl _, by simp [Independent], by simp⟩

-- Use the outgoing bound once and average incoming degrees on each subset.
theorem directed (r : I → I → Prop) [DecidableRel r] (s : Finset I)
    (deg : ∀ x ∈ s, (s.filter (r x)).card ≤ d) :
    ∃ t ⊆ s, Independent r t ∧ s.card ≤ t.card * (2*d+1) := by
  classical
  apply thin
  intro u sub ne
  have out (x : I) (hx : x ∈ u) : (u.filter (r x)).card ≤ d :=
    (card_le_card (filter_subset_filter (r x) sub)).trans (deg x (sub hx))
  have inc : ∃ x ∈ u, (u.filter fun y => r y x).card ≤ d := by
    by_contra! large
    have strict := sum_lt_sum_of_nonempty ne large
    have eq : ∑ x ∈ u, (u.filter fun y => r y x).card =
        ∑ y ∈ u, (u.filter (r y)).card := by
      simp_rw [card_eq_sum_ones, sum_filter]
      rw [sum_comm]
    rw [eq] at strict
    exact (not_lt_of_ge (sum_le_sum out)) strict
  obtain ⟨x, hx, bound⟩ := inc
  refine ⟨x, hx, insert x (u.filter (r x) ∪ u.filter (fun y => r y x)),
    mem_insert_self _ _, ?_, ?_⟩
  · apply (card_insert_le _ _).trans
    have h := (card_union_le _ _).trans (Nat.add_le_add (out x hx) bound)
    omega
  · intro y hy h
    exact ⟨fun e => h (mem_insert_of_mem (mem_union_left _ (mem_filter.mpr ⟨hy, e⟩))),
      fun e => h (mem_insert_of_mem (mem_union_right _ (mem_filter.mpr ⟨hy, e⟩)))⟩

-- For one grade the symmetric conflict graph has maximum degree 2Q.
theorem symmetric (r : I → I → Prop) [DecidableRel r] (s : Finset I)
    (symm : ∀ i j, r i j → r j i)
    (deg : ∀ x ∈ s, (s.filter (r x)).card ≤ d) :
    ∃ t ⊆ s, Independent r t ∧ s.card ≤ t.card * (d+1) := by
  classical
  apply thin
  intro u sub ne
  obtain ⟨x, hx⟩ := ne
  refine ⟨x, hx, insert x (s.filter (r x)), mem_insert_self _ _,
    (card_insert_le _ _).trans (Nat.add_le_add_right (deg x (sub hx)) 1), ?_⟩
  intro y hy h
  have no : ¬ r x y := fun e => h (mem_insert_of_mem (mem_filter.mpr ⟨sub hy,e⟩))
  exact ⟨no, fun e => no (symm y x e)⟩

-- Endpoints of a maximum matching hit every exceptional pair.
theorem cover (edges : Finset (Finset I))
    (two : ∀ a ∈ edges, a.card = 2)
    (bound : ∀ t ⊆ edges, Independent (fun a b => ∃ x, x ∈ a ∧ x ∈ b) t → t.card ≤ m) :
    ∃ z : Finset I, z.card ≤ 2*m ∧ ∀ a ∈ edges, ∃ x ∈ a, x ∈ z := by
  classical
  let meet : Finset I → Finset I → Prop := fun a b => ∃ x, x ∈ a ∧ x ∈ b
  let ok := edges.powerset.filter (Independent meet)
  have some : ok.Nonempty := ⟨∅, by simp [ok, Independent]⟩
  obtain ⟨t, ht, maximal⟩ := exists_max_image ok Finset.card some
  obtain ⟨sub, free⟩ := mem_filter.mp ht
  have sub' := mem_powerset.mp sub
  refine ⟨t.biUnion id, ?_, ?_⟩
  · calc
      _ ≤ ∑ x ∈ t, (id x).card := card_biUnion_le
      _ = ∑ _x ∈ t, 2 := sum_congr rfl fun x hx => two x (sub' hx)
      _ = 2*t.card := by simp [Nat.mul_comm]
      _ ≤ 2*m := Nat.mul_le_mul_left _ (bound t sub' free)
  · intro a ha
    by_contra! disj
    have sep : ∀ b ∈ t, ∀ x ∈ a, x ∉ b := by
      intro b hb x hx h
      exact disj x hx (mem_biUnion.mpr ⟨b, hb, h⟩)
    have anew : a ∉ t := by
      obtain ⟨x,hx⟩ := card_pos.mp (show 0 < a.card by rw [two a ha]; decide)
      exact fun h => sep a h x hx hx
    have add : insert a t ∈ ok := by
      refine mem_filter.mpr ⟨mem_powerset.mpr (insert_subset ha sub'), ?_⟩
      intro i hi' j hj' ne
      rcases mem_insert.mp hi' with rfl|hi <;> rcases mem_insert.mp hj' with rfl|hj
      · exact (ne rfl).elim
      · rintro ⟨x, x1, x2⟩
        exact sep j hj x x1 x2
      · rintro ⟨x, x1, x2⟩
        exact sep i hi x x2 x1
      · exact free i hi j hj ne
    have more := maximal _ add
    rw [card_insert_of_not_mem anew] at more
    exact (Nat.not_succ_le_self _) more

-- Preserve a prescribed set of reads while reaching a given density.
theorem pad [DecidableEq I] (u marked blocked : Finset I)
    (room : m + blocked.card ≤ u.card) (small : marked.card ≤ m) :
    ∃ s ⊆ u, Disjoint marked s ∧ Disjoint blocked s ∧ (marked ∪ s).card = m := by
  have enough : m - marked.card ≤ (u \ (marked ∪ blocked)).card := by
    have lower := le_card_sdiff (marked ∪ blocked) u
    have upper := card_union_le marked blocked
    omega
  obtain ⟨s, sub, eq⟩ := exists_subset_card_eq enough
  have dis : Disjoint (marked ∪ blocked) s := disjoint_sdiff.mono_right sub
  obtain ⟨a,b⟩ := disjoint_union_left.mp dis
  exact ⟨s, Subset.trans sub sdiff_subset, a, b, by rw [card_union_of_disjoint a, eq]; omega⟩

-- A matching need only have one more pair than the critical size.
theorem room {N p A C : ℕ} (large : 12 ≤ N) (cost : 12*(p*(A+2*C)) ≤ N)
    (poly : 4*A ≤ N) :
    4 ≤ N/2 ∧ 1+2*(p*C+1) ≤ N/2 ∧ N/2+(p+1)*A ≤ N := by
  rw [Nat.mul_add p, ← Nat.mul_assoc p, Nat.mul_comm p 2, Nat.mul_assoc 2] at cost
  rw [Nat.succ_mul p A]
  omega

#print axioms pad
#print axioms room
#print axioms thin
#print axioms directed
#print axioms symmetric
#print axioms cover
end JointPacking
