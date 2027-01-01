import PortBuckets
import Mathlib.Data.Real.Basic

/- PortBuckets supplies the disjoint-pair mass and the rectangle theorem.
   The clique slack may vanish on double hits too. We use no converse to
   the two implications below, and we allow overlaps among all sublists. -/
namespace ExitRows

open Finset PortBuckets

variable {α : Type} [DecidableEq α] {b : ℕ}

def Covered (F : Finset (Finset α)) (b : ℕ) : Prop :=
  ∃ L R : Fin b → Finset α → Prop, ∀ a ∈ F, ∀ x,
    (Disjoint a x → ∃ i, L i a ∧ R i x) ∧
    (∀ i, L i a → R i x → (a ∩ x).card ≠ 1)

theorem trace_bound {F : Finset (Finset α)} {s : Finset α}
    (h : Covered F b) (hs : F.Shatters s) :
    3 ^ s.card ≤ b * 2 ^ s.card := by
  classical
  obtain ⟨L, R, h⟩ := h
  let U := fun (i : Fin b) (t : Finset α) => ∃ a ∈ F, s ∩ a = t ∧ L i a
  have restrict {x : Finset α} (hx : x ⊆ s) (a : Finset α) :
      (s ∩ a) ∩ x = a ∩ x := by
    rw [inter_comm s a, inter_assoc, inter_eq_right.mpr hx]
  have each (i : Fin b) : mass s.toList (rect (U i) (R i)) ≤ 2 ^ s.card := by
    rw [← length_toList (s := s)]
    apply rectangle s.toList s.nodup_toList
    rw [toList_toFinset]
    intro t _ x hx ht hr
    obtain ⟨a, ha, rfl, hl⟩ := ht
    rw [restrict hx]
    exact (h a ha x).2 i hl hr
  have allPairs : mass s.toList (fun _ _ => 1) ≤
      mass s.toList (fun t x => ∑ i, rect (U i) (R i) t x) := by
    apply mono _ s.nodup_toList
    rw [toList_toFinset]
    intro t ht x hx htx
    obtain ⟨a, ha, eq⟩ := hs ht
    have empty : Disjoint a x := by
      rw [disjoint_iff_inter_eq_empty, ← restrict hx, eq]
      exact disjoint_iff_inter_eq_empty.mp htx
    obtain ⟨i, hl, hr⟩ := (h a ha x).1 empty
    have hit : rect (U i) (R i) t x = 1 := if_pos ⟨⟨a, ha, eq, hl⟩, hr⟩
    rw [← hit]
    exact single_le_sum (f := fun j => rect (U j) (R j) t x)
      (fun _ _ => Nat.zero_le _) (mem_univ i)
  rw [total, length_toList, many s.toList univ (fun i => rect (U i) (R i))] at allPairs
  exact allPairs.trans (by simpa using sum_le_sum (s := univ) (fun i _ => each i))

variable {n k : ℕ}

def small (n b : ℕ) : Finset (Finset (Fin n)) :=
  univ.filter fun s => 3 ^ s.card ≤ b * 2 ^ s.card

theorem thin {F : Finset (Finset (Fin n))} (h : Covered F b) :
    F.card ≤ (small n b).card := by
  refine (card_le_card_shatterer F).trans (card_le_card ?_)
  intro s hs
  exact mem_filter.mpr ⟨mem_univ _, trace_bound h (mem_shatterer.mp hs)⟩

/- V is the complete feasible set of the negative lift, potentially infinite.
    Rows record only the selected physical indices. A disappearing sublist
    certifies the test on every point where that sublist is tight. -/
variable {V : Type} (rows : V → Finset (Fin k))
  (wins : V → Finset (Finset (Fin n)))

def Changes (I : Finset (Fin k)) (a : Finset (Fin n)) : Prop :=
  (∃ v, I ⊆ rows v) ∧ ∀ v, I ⊆ rows v → a ∈ wins v

theorem extend {I J : Finset (Fin k)} {a : Finset (Fin n)}
    (h : Changes rows wins I a) (hIJ : I ⊆ J) (live : ∃ v, J ⊆ rows v) :
    Changes rows wins J a :=
  ⟨live, fun v hv => h.2 v (hIJ.trans hv)⟩

variable {tests : Finset (Finset (Fin n))} {labels : Finset (Finset (Fin k))}

/-- A second trace bound now acts on physical labels, irrespective of the
    number of simplices or which one was selected for each test. -/
theorem price (cost : ∀ v, Covered (wins v) b)
    (separates : ∀ a ∈ tests, ∃ I ∈ labels, Changes rows wins I a) :
    tests.card ≤ labels.card * (small n b).card := by
  classical
  let group := fun I => tests.filter fun a => Changes rows wins I a
  have cap (I) : (group I).card ≤ (small n b).card := by
    by_cases live : ∃ v, I ⊆ rows v
    · obtain ⟨v, hv⟩ := live
      refine (card_le_card ?_).trans (thin (cost v))
      intro a ha
      exact (mem_filter.mp ha).2.2 v hv
    · have empty : group I = ∅ := by
        apply eq_empty_iff_forall_not_mem.mpr
        intro a ha
        exact live (mem_filter.mp ha).2.1
      simp [empty]
  have cover : tests ⊆ labels.biUnion group := by
    intro a ha
    obtain ⟨I, hi, hit⟩ := separates a ha
    exact mem_biUnion.mpr ⟨I, hi, mem_filter.mpr ⟨ha, hit⟩⟩
  have count := ((card_le_card cover).trans card_biUnion_le).trans
    (sum_le_sum fun I _ => cap I)
  simpa using count

theorem physical_trace (cost : ∀ v, Covered (wins v) b)
    (separates : ∀ a ∈ tests, ∃ I ∈ labels, Changes rows wins I a) (d : ℕ)
    (large : (univ.filter (fun s : Finset (Fin k) => s.card < d)).card *
      (small n b).card < tests.card) :
    ∃ s : Finset (Fin k), d ≤ s.card ∧ labels.Shatters s := by
  by_contra bad
  have bound : labels.shatterer ⊆ univ.filter (fun s => s.card < d) := by
    intro s hs
    exact mem_filter.mpr ⟨mem_univ _, lt_of_not_ge fun h =>
      bad ⟨s, h, mem_shatterer.mp hs⟩⟩
  exact (not_le_of_gt large) ((price rows wins cost separates).trans
    (Nat.mul_le_mul_right _ ((card_le_card_shatterer labels).trans (card_le_card bound))))

/-- In a minimal separating label, deleting any one index leaves a
    feasible point that fails the price and slackens just that index
    among the selected rows. -/
theorem release {I : Finset (Fin k)} {a : Finset (Fin n)}
    (h : Changes rows wins I a) (i : Fin k) (hi : i ∈ I)
    (needed : ¬ Changes rows wins (I.erase i) a) :
    ∃ v, I.erase i ⊆ rows v ∧ i ∉ rows v ∧ a ∉ wins v := by
  by_contra no
  apply needed
  refine ⟨?_, ?_⟩
  · obtain ⟨v, hv⟩ := h.1
    exact ⟨v, (erase_subset i I).trans hv⟩
  intro v hv
  by_cases mem : i ∈ rows v
  · apply h.2 v
    rw [← insert_erase hi]
    exact insert_subset mem hv
  exact by_contra fun loss => no ⟨v, hv, mem, loss⟩

/-- On a set of jointly tight rows with single-index releases, even
    a constant linear combination of their real slacks is trivial.
    Affineness is needed only to interpret this as normal independence. -/
theorem independent (slack : Fin k → V → ℝ)
    (tight : ∀ i v, i ∈ rows v ↔ slack i v = 0)
    {I : Finset (Fin k)} (base : ∃ v, I ⊆ rows v)
    (free : ∀ i ∈ I, ∃ v, I.erase i ⊆ rows v ∧ i ∉ rows v)
    (w : Fin k → ℝ) (c : ℝ)
    (constant : ∀ v, ∑ i ∈ I, w i * slack i v = c) :
    ∀ i ∈ I, w i = 0 := by
  obtain ⟨v, hv⟩ := base
  have zero : c = 0 := by
    rw [← constant v]
    exact sum_eq_zero fun j hj => mul_eq_zero_of_right _ ((tight j v).mp (hv hj))
  intro i hi
  obtain ⟨u, hu, absent⟩ := free i hi
  have eq := (constant u).trans zero
  rw [sum_eq_single_of_mem i hi (fun j hj hji =>
    mul_eq_zero_of_right _ ((tight j u).mp (hu (mem_erase.mpr ⟨hji, hj⟩))))] at eq
  exact (mul_eq_zero.mp eq).resolve_right fun h => absent ((tight i u).mpr h)

#print axioms trace_bound
#print axioms thin
#print axioms extend
#print axioms price
#print axioms physical_trace
#print axioms release
#print axioms independent
end ExitRows
