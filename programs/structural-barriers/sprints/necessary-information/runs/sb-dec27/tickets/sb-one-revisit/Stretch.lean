import Order

/-! The next stretch of table tests depends only on the starting
continuation and the table. The same stretches determine address markers. -/
namespace Revisit.Tree
open Finset
variable {A I W : Type}

lemma Reaches.trans {y : W → Bool} {t u v : Tree W Bool} {p q : List W}
    (h : Reaches y t p u) (k : Reaches y u q v) : Reaches y t (p ++ q) v := by
  induction h with
  | here => exact k
  | step _ ih => exact .step (ih k)

def chunk (x : Table I) : Tree (A ⊕ I) Bool → List I
  | leaf _ => []
  | ask (.inl _) _ => []
  | ask (.inr i) f => i :: chunk x (f (x i))

def finish (x : Table I) : Tree (A ⊕ I) Bool → Tree (A ⊕ I) Bool
  | leaf b => leaf b
  | ask (.inl a) f => ask (.inl a) f
  | ask (.inr i) f => finish x (f (x i))

variable (T : Tree (A ⊕ I) Bool) (addr : I → A → Bool) (i : I) (x : Table I)

lemma follow : Reaches (diag addr i x) T ((T.chunk x).map Sum.inr) (T.finish x) := by
  induction T with
  | leaf => exact .here _
  | ask w f ih =>
    cases w with
    | inl => exact .here _
    | inr j => exact .step (ih (x j))

lemma boundary (lt : (T.chunk x).length < (cells (T.wires (diag addr i x))).length) :
    (T.chunk x).length ∈ stops (T.wires (diag addr i x)) := by
  induction T with
  | leaf => simp [cells,wires,chunk] at lt
  | ask w f ih =>
    cases w with
    | inl => simp [wires,stops,chunk]
    | inr j =>
      rw [chunk,wires,cells,List.length_cons,List.length_cons] at lt
      exact mem_image.mpr ⟨_,ih (x j) (Nat.lt_of_succ_lt_succ lt),rfl⟩

lemma first (a : ℕ) (h : a ∈ stops (T.wires (diag addr i x))) :
    (T.chunk x).length ∈ stops (T.wires (diag addr i x)) ∧ (T.chunk x).length ≤ a := by
  induction T generalizing a with
  | leaf => simp [wires,stops] at h
  | ask w f ih =>
    cases w with
    | inl => simp [wires,stops,chunk]
    | inr j =>
      rw [wires,stops] at h
      obtain ⟨b,hb,rfl⟩ := mem_image.mp h
      obtain ⟨ha,le⟩ := ih (x j) _ hb
      exact ⟨mem_image.mpr ⟨_,ha,rfl⟩, Nat.succ_le_succ le⟩

/-- At rank s skip all address queries up to the next table test.
At exhaustion skip to the output. -/
structure Cut (T : Tree (A ⊕ I) Bool) (y : Assignment A I) (s : ℕ) where
  past : List (A ⊕ I)
  rest : Tree (A ⊕ I) Bool
  hit : Reaches y T past rest
  take : cells past = (cells (T.wires y)).take s
  ready : ∀ x : Table I, 0 < (cells (rest.wires y)).length → 0 < (rest.chunk x).length

noncomputable def cut (y : Assignment A I) (s : ℕ) : Cut T y s := by
  induction T generalizing s with
  | leaf b => exact ⟨[],leaf b,.here _,by simp [cells,wires],by simp [wires,cells]⟩
  | ask w f ih =>
    cases w with
    | inl a =>
      let c := ih (y (.inl a)) s
      exact ⟨.inl a :: c.past,c.rest,.step c.hit,c.take,c.ready⟩
    | inr j =>
      cases s with
      | zero => exact ⟨[],_,.here _,rfl,by simp [chunk]⟩
      | succ s =>
        let c := ih (y (.inr j)) s
        exact ⟨.inr j :: c.past,c.rest,.step c.hit,congrArg (List.cons j) c.take,c.ready⟩

namespace Cut
variable {T : Tree (A ⊕ I) Bool} {y : Assignment A I} {s : ℕ} (c : Cut T y s)

lemma length (hs : s ≤ (cells (T.wires y)).length) : (cells c.past).length = s := by
  rw [c.take,List.length_take,min_eq_left hs]

lemma split : (cells (T.wires y)).length =
    (cells c.past).length + (cells (c.rest.wires y)).length := by
  rw [c.hit.concat,cells_append,List.length_append]

lemma positive (hs : s < (cells (T.wires y)).length) (x : Table I) :
    0 < (c.rest.chunk x).length := by
  apply c.ready
  have := c.split
  have := c.length hs.le
  omega

section Diagonal
variable {addr : I → A → Bool} {i : I} {x : Table I}
  (d : Cut T (diag addr i x) s)
include d

lemma extend (hs : s ≤ (cells (T.wires (diag addr i x))).length) :
    (cells (T.wires (diag addr i x))).take (s + (d.rest.chunk x).length) =
      cells d.past ++ d.rest.chunk x := by
  rw [d.hit.concat,(follow d.rest addr i x).concat,cells_append,cells_append,cells_map,
    ← List.append_assoc,← (show (cells d.past ++ d.rest.chunk x).length =
      s + (d.rest.chunk x).length by rw [List.length_append,d.length hs]),List.take_left]

lemma mark (hs : s + (d.rest.chunk x).length < (cells (T.wires (diag addr i x))).length) :
    s + (d.rest.chunk x).length ∈ stops (T.wires (diag addr i x)) := by
  have le : s ≤ (cells (T.wires (diag addr i x))).length := by omega
  rw [d.hit.concat,stops_append]
  refine Or.inr ⟨_,boundary d.rest addr i x ?_,by rw [d.length le]⟩
  have := d.split
  have := d.length le
  omega

lemma next_mark {a : ℕ} (ha : a ∈ stops (T.wires (diag addr i x))) (hs : s < a) :
    s + (d.rest.chunk x).length ∈ stops (T.wires (diag addr i x)) ∧
      s + (d.rest.chunk x).length ≤ a := by
  have len := d.length (hs.le.trans (stop_le _ _ ha))
  rw [d.hit.concat,stops_append] at ha ⊢
  rcases ha with hp|⟨k,hk,eq⟩
  · have := stop_le _ _ hp
    omega
  obtain ⟨stop,le⟩ := first d.rest addr i x k hk
  exact ⟨Or.inr ⟨_,stop,by rw [len]⟩,by omega⟩

end Diagonal
end Cut
#print axioms first
#print axioms cut
end Revisit.Tree
