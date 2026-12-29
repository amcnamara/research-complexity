import Std

/- Greedy extraction after the high-use and forbidden positions
   have been discarded. Conflict includes sharing a source gate. -/
namespace Aggregate
variable {α : Type}

theorem partition (f : α → Bool) (xs : List α) :
    (xs.filter f).length + (xs.filter (fun x => !(f x))).length = xs.length := by
  induction xs with
  | nil => rfl
  | cons x xs ih => cases h : f x <;> simp [List.filter, h] <;> omega

theorem select (conflict : α → α → Bool) (loss : Nat)
    (n : Nat) (pool : List α)
    (cost : ∀ x ∈ pool, (pool.filter (conflict x)).length ≤ loss)
    (space : n*loss ≤ pool.length)
    (positive : 0 < loss) :
    ∃ xs : List α, xs.length = n ∧ (∀ x ∈ xs, x ∈ pool) ∧
      xs.Pairwise (fun x y => conflict x y = false) := by
  induction n generalizing pool with
  | zero => exact ⟨[], by simp⟩
  | succ n ih =>
    rw [Nat.succ_mul] at space
    obtain ⟨a, ha⟩ : ∃ a, a ∈ pool := by
      cases pool with
      | nil => simp at space; omega
      | cons a tail => exact ⟨a, List.mem_cons_self⟩
    let left := pool.filter (fun x => !(conflict a x))
    have room : n*loss ≤ left.length := by
      have tot := partition (conflict a) pool
      have := cost a ha
      unfold left
      omega
    have cap : ∀ x ∈ left, (left.filter (conflict x)).length ≤ loss := by
      intro x hx
      have sub : left.Sublist pool := List.filter_sublist
      have hx' := sub.subset hx
      exact Nat.le_trans (sub.filter (conflict x)).length_le (cost x hx')
    obtain ⟨xs, len, survived, pair⟩ := ih left cap room
    refine ⟨a :: xs, by simp [len], ?_, List.pairwise_cons.mpr ⟨?_, pair⟩⟩
    · intro x hx
      rcases List.mem_cons.mp hx with rfl | h
      · exact ha
      · exact (List.mem_filter.mp (survived x h)).1
    · intro x hx
      have := (List.mem_filter.mp (survived x hx)).2
      simpa using this

/-- P positions are genuine triples. D other ones have at least
    four literal copies each. Lost positions need not be printed. -/
theorem surplus (P D lost K U other : Nat)
    (partition : P+D+lost = 2*K)
    (used : 3*P+other ≤ U) (lower : 4*D ≤ other) :
    6*K+D ≤ U+3*lost ∧ other+6*K ≤ U+3*(D+lost) := by omega

#print axioms partition
#print axioms select
#print axioms surplus
end Aggregate
