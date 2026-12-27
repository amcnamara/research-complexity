import Std

/- Deterministic part after a trajectory avoids every exceptional event.
   Extend positive endpoints and mentions by empty sets outside the steps. -/
namespace LogMix

structure Walk (V : Type) where
  onPath : Nat → V → Prop
  mention : Nat → V → Prop
  fixed : Nat → List V
  positive : Nat → List V
  pos : ∀ i v, v ∈ positive i → onPath i v ∧ mention i v
  size : ∀ i, (positive i).length ≤ 2
  right : ∀ i j v, i < j → onPath i v → mention j v →
    v ∈ fixed (i+1) ∧ onPath (i+1) v
  left : ∀ i j v, j < i → onPath i v → mention j v →
    v ∈ fixed i ∧ onPath (i-1) v

variable {V : Type} (p : Walk V)

theorem forward (i j : Nat) (v : V) (start : p.onPath i v) (dest : p.mention j v)
    (m : Nat) (lo : i ≤ m) (hi : m ≤ j) :
    p.onPath m v ∧ (i < m → v ∈ p.fixed m) := by
  induction m with
  | zero => obtain rfl : i = 0 := by omega
            exact ⟨start, by omega⟩
  | succ m ih =>
    by_cases e : i = m+1
    · exact ⟨e ▸ start, by omega⟩
    have h := p.right m j v hi (ih (by omega) (by omega)).1 dest
    exact ⟨h.2, fun _ => h.1⟩

theorem reaches (i j : Nat) (v : V) (start : p.onPath i v) (dest : p.mention j v) :
    p.onPath j v := by
  by_cases h : i ≤ j
  · exact (forward p i j v start dest j h (Nat.le_refl _)).1
  · have go (n : Nat) (hs : p.onPath n v) (gt : j ≤ n) : p.onPath j v := by
      induction n with
      | zero => obtain rfl : j = 0 := by omega
                exact hs
      | succ n ih =>
        by_cases e : j = n+1
        · exact e.symm ▸ hs
        · exact ih (p.left _ j v (by omega : j < n + 1) hs dest).2 (by omega)
    exact go i start (by omega)

theorem signs (i j : Nat) (u v : V)
    (hitU : u ∈ p.positive i) (hitV : v ∈ p.positive i)
    (askU : p.mention j u) (askV : p.mention j v) :
    ¬ ¬ (p.onPath j u ∧ p.onPath j v) := by
  intro miss
  exact miss ⟨reaches p i j u (p.pos i u hitU).1 askU,
              reaches p i j v (p.pos i v hitV).1 askV⟩

private theorem latest (f : V → Nat) (xs : List V) (h : xs ≠ []) :
    ∃ u ∈ xs, ∀ v ∈ xs, f v ≤ f u := by
  induction xs with
  | nil => contradiction
  | cons x xs ih =>
    by_cases e : xs = []
    · subst xs
      exact ⟨x, by simp⟩
    obtain ⟨y, hy, hmax⟩ := ih e
    by_cases hxy : f x ≤ f y
    · exact ⟨y, .tail _ hy, fun v hv => (List.mem_cons.mp hv).elim
        (fun eq => eq ▸ hxy) (hmax v)⟩
    · exact ⟨x, .head _, fun v hv => (List.mem_cons.mp hv).elim
        (fun eq => Nat.le_of_eq (congrArg f eq)) (fun hm => Nat.le_trans (hmax v hm) (by omega))⟩

private theorem subsetCard {xs ys : List V} (nd : xs.Nodup) (sub : xs ⊆ ys) :
    xs.length ≤ ys.length := by
  classical
  induction xs generalizing ys with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨fresh, tail⟩ := List.nodup_cons.mp nd
    have mem : x ∈ ys := sub (.head _)
    have ht : xs ⊆ ys.erase x := by
      intro v hv
      have ne : v ≠ x := fun e => fresh (e ▸ hv)
      exact (List.mem_erase_of_ne ne).mpr (sub (.tail _ hv))
    have h := ih tail ht
    have hp := List.length_pos_of_mem mem
    rw [List.length_erase_of_mem mem] at h
    rw [List.length_cons]
    omega

theorem cliqueSize (bound : Nat) (cap : ∀ i, (p.fixed i).length ≤ bound)
    (xs : List V) (nd : xs.Nodup)
    (first : V → Nat) (occ : ∀ v ∈ xs, v ∈ p.positive (first v))
    (earliest : ∀ v ∈ xs, ∀ j, v ∈ p.positive j → first v ≤ j)
    (clique : ∀ u ∈ xs, ∀ v ∈ xs, u ≠ v →
      ∃ j, u ∈ p.positive j ∧ v ∈ p.positive j) :
    xs.length ≤ bound + 2 := by
  by_cases h : xs = []
  · simp [h]
  obtain ⟨u, hu, hm⟩ := latest first xs h
  have sub : xs ⊆ p.fixed (first u) ++ p.positive (first u) := by
    intro v hv
    apply List.mem_append.mpr
    have hi := hm v hv
    by_cases he : first v = first u
    · exact .inr (he ▸ occ v hv)
    have ne : u ≠ v := fun e => he (congrArg first e.symm)
    obtain ⟨j, uj, vj⟩ := clique u hu v hv ne
    exact .inl ((forward p (first v) j v (p.pos _ v (occ v hv)).1
      (p.pos _ v vj).2 (first u) hi (earliest u hu j uj)).2 (by omega))
  have hlen := subsetCard nd sub
  rw [List.length_append] at hlen
  exact Nat.le_trans hlen (Nat.add_le_add (cap _) (p.size _))

#print axioms signs
#print axioms cliqueSize
end LogMix
