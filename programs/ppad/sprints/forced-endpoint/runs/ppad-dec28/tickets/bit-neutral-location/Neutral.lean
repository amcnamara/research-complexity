import Mathlib.Data.Fintype.Card
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith

/-!
Adaptive observations in a family indexed by the outer exit and a freely placed
inner experiment. See pool.md for the graph interpretation of a record.
-/
namespace Neutral
open Finset
open scoped Classical
noncomputable section

inductive Query (A V T : Type) where
  | done (result : T)
  | step (address : A) (next : V → Query A V T)

variable {A V T I : Type}

/-- Record every address, including repetitions, in order. -/
def run (x : A → V) : Query A V T → T × List A
  | .done t => (t, [])
  | .step a next =>
    let z := run x (next (x a))
    (z.1, a :: z.2)

theorem replay (x y : A → V) (p : Query A V T)
    (h : ∀ a ∈ (run x p).2, y a = x a) : run y p = run x p := by
  induction p with
  | done => rfl
  | step a next ih =>
    simp only [run, List.mem_cons] at h
    have first := h a (Or.inl rfl)
    have rest := ih (x a) (fun b hb => h b (Or.inr hb))
    simp only [run, first, rest]

inductive Address (I : Type) where
  | row (i : I)     -- paired with its connector
  | inverse (j : I)
  | dest (j : I)
  | back (j : I)
  | start (j : I)
  | switch (j : I)
  | top (j : I)

open Address

def slot : Address I → I
  | row i | inverse i | dest i | back i | start i | switch i | top i => i

def inner : Address I → Prop
  | dest _ | back _ | start _ => True
  | _ => False

def hidden (miss : I) (D : Finset I) (a : Address I) : Prop :=
  a = row miss ∨ (inner a ∧ slot a ∈ D)

def spare [Fintype I] (seen : Finset (Address I)) : Finset I :=
  univ \ ((seen.filter inner).image slot)

theorem plenty [Fintype I] (seen : Finset (Address I)) :
    Fintype.card I ≤ (spare seen).card + seen.card := by
  have budget : ((seen.filter inner).image slot).card ≤ seen.card :=
    card_image_le.trans (card_filter_le _ _)
  rw [spare, card_sdiff (subset_univ _), card_univ]
  omega

/-- The same set and the same start work for every legal inner experiment.
The extension is abstract, with the allowed change set as its only premise. -/
theorem placement [Fintype I] (x : Address I → V)
    (p : Query (Address I) V T) (miss : I)
    (unread : row miss ∉ (run x p).2)
    (room : (run x p).2.length + 2 ≤ Fintype.card I) :
    ∃ (D : Finset I) (s : I), s ∈ D ∧ 2 ≤ D.card ∧
      Fintype.card I ≤ D.card + (run x p).2.length ∧
      ∀ y : Address I → V, (∀ a, y a ≠ x a → hidden miss D a) →
        run y p = run x p := by
  let seen := (run x p).2.toFinset
  let D := spare seen
  have size : Fintype.card I ≤ D.card + (run x p).2.length :=
    (plenty seen).trans (Nat.add_le_add_left (List.toFinset_card_le _) _)
  have two : 2 ≤ D.card := by omega
  obtain ⟨s,hs⟩ := card_pos.mp (show 0 < D.card by omega)
  refine ⟨D,s,hs,two,size,?_⟩
  intro y support
  apply replay
  intro a ha
  apply Classical.byContradiction
  intro different
  rcases support a different with same | ⟨isInner,inside⟩
  · exact unread (same ▸ ha)
  · have hit : a ∈ seen := List.mem_toFinset.mpr ha
    exact (mem_sdiff.mp inside).2
      (mem_image.mpr ⟨a, mem_filter.mpr ⟨hit,isInner⟩, rfl⟩)

/-- The inner exchange rules out preserving a blue raw answer on all members
of a sufficiently large inner family. This gives a necessary read with the
placement chosen after the transcript, not part of the public data. -/
theorem must_read [Fintype I] (x : Address I → V)
    (p : Query (Address I) V T) (miss : I) (r : ℕ)
    (room : (run x p).2.length + 2*r + 2 ≤ Fintype.card I)
    (inner_exchange : ∀ (D : Finset I) (s : I), s ∈ D → 2 ≤ D.card →
      (∀ y : Address I → V, (∀ a, y a ≠ x a → hidden miss D a) →
        run y p = run x p) → 2*(D.card-1) ≤ (D.card-1)+2*r) :
    row miss ∈ (run x p).2 := by
  apply Classical.byContradiction
  intro unread
  obtain ⟨D,s,hs,two,budget,stable⟩ := placement x p miss unread (by omega)
  have upper := inner_exchange D s hs two stable
  omega

/-- One common setup is charged once. The raw probes are charged once per
answer. There is no factor e on the cost of a correction predicate. -/
theorem resources {n u q r e : ℕ} (positive : 1 ≤ q)
    (large : u + 8*(e+1)*q + 2*r + 4 ≤ n) :
    u + q + 2*r + 2 < n ∧ u + (e+1)*q < n ∧
    (∀ d : ℕ, n ≤ d + (u+q) → 2*r < d-1) ∧
    (∀ m : ℕ, n ≤ m+u → 2*e+1 ≤ m-1 ∧ 8*(e+1)*q ≤ m-1) := by
  have pq := Nat.mul_le_mul_left (e+1) positive
  have scaled : 8*(e+1)*q = 8*((e+1)*q) := Nat.mul_assoc ..
  have ge : q ≤ (e+1)*q := Nat.le_mul_of_pos_left q (by omega)
  rw [scaled] at large
  rw [Nat.mul_one] at pq
  refine ⟨by omega, by omega, ?_, ?_⟩
  · intro d hd
    omega
  · intro m hm
    rw [scaled]
    omega

/-- Three successive observation sets can be fixed simultaneously when
each spends fewer than one third of a field's threshold. -/
theorem three {w : ℕ} (a b c : Finset A)
    (ha : 3*a.card < w) (hb : 3*b.card < w) (hc : 3*c.card < w) :
    (a ∪ b ∪ c).card < w := by
  have one := card_union_le a b
  have two := card_union_le (a ∪ b) c
  omega

/-- Rounding the printed stages. No population estimate is needed when
the raw answer cannot make even one record heavy. -/
theorem bits {u q r b U Q V n e : ℕ}
    (setup : u < b*(U+1)) (raw : q < b*(Q+1)) (test : r < b*(V+1))
    (large : U+8*(e+1)*Q+2*V+4 ≤ n) :
    u + q + 2*r < b*n ∧ (1 ≤ Q → u + (e+1)*q < b*n) := by
  have room := Nat.mul_le_mul_left b large
  have bq : b*Q ≤ b*((e+1)*Q) := Nat.mul_le_mul_left b
    (Nat.le_mul_of_pos_left Q (by omega))
  have terms := Nat.zero_le (b*((e+1)*Q))
  have nonneg := Nat.zero_le b
  constructor
  · linarith
  · intro pos
    have many : b*(e+1) ≤ b*((e+1)*Q) :=
      Nat.mul_le_mul_left b (Nat.le_mul_of_pos_right (e+1) pos)
    have bound := Nat.mul_lt_mul_of_pos_left raw (show 0 < e+1 by omega)
    linarith [Nat.zero_le (b*V)]

#print axioms replay
#print axioms plenty
#print axioms placement
#print axioms must_read
#print axioms bits
#print axioms resources
#print axioms three

end
end Neutral
