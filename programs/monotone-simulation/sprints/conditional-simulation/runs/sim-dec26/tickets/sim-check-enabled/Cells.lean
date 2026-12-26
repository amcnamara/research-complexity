import Mathlib.Data.Fintype.Card

namespace Enabled
open Finset

variable {u : ℕ} {I A D : Type}

/-- One left and one right choice per vertex. None encodes nonmembership.
    A cell is used exactly when its row-column pair is in the image. -/
def Selected (row : I → A) (col : I → D) (on : I → Prop)
    (edge : I → Fin u → Fin u → Prop) (k : ℕ) : Prop :=
  ∃ (a : A) (d : D) (l : Fin u → Option A) (r : Fin u → Option D),
    (∃ i, row i = a ∧ col i = d ∧ on i) ∧
    (∀ x b, l x = some b → b = a) ∧ (∀ x c, r x = some c → c = d) ∧
    (∀ x, (l x).isSome = (r x).isSome) ∧
    (univ.filter fun x => (l x).isSome = true).card = k ∧
    (∀ x y b c, x < y → l x = some b → r y = some c →
      ∃ i, row i = b ∧ col i = c ∧ edge i x y)

/-- This permits arbitrary enable masks and a partially occupied grid.
    In particular it applies to each initial segment on the same positions. -/
theorem oneCell (row : I → A) (col : I → D)
    (uniq : ∀ i j, row i = row j → col i = col j → i = j)
    (on : I → Prop) (edge : I → Fin u → Fin u → Prop) (k : ℕ) :
    Selected row col on edge k ↔
      ∃ i, on i ∧ ∃ S : Finset (Fin u), S.card = k ∧
        ∀ x ∈ S, ∀ y ∈ S, x < y → edge i x y := by
  constructor
  · rintro ⟨a, d, l, r, ⟨i, ha, hd, hi⟩, left, right, same, cnt, read⟩
    refine ⟨i, hi, univ.filter (fun x => (l x).isSome = true), cnt, ?_⟩
    intro x hx y hy lt
    have xx := (mem_filter.mp hx).2
    have yy := (mem_filter.mp hy).2
    rw [same y] at yy
    obtain ⟨b, hb⟩ := Option.isSome_iff_exists.mp xx
    obtain ⟨c, hc⟩ := Option.isSome_iff_exists.mp yy
    obtain ⟨j, bj, cj, e⟩ := read x y b c lt hb hc
    have eq : j = i := uniq j i ((bj.trans (left x b hb)).trans ha.symm)
      ((cj.trans (right y c hc)).trans hd.symm)
    exact eq ▸ e
  · rintro ⟨i, hi, S, cnt, valid⟩
    let l (x : Fin u) := if x ∈ S then some (row i) else none
    let r (x : Fin u) := if x ∈ S then some (col i) else none
    refine ⟨row i, col i, l, r, ⟨i, rfl, rfl, hi⟩, ?_, ?_, ?_, ?_, ?_⟩
    · intro x b hb
      by_cases h : x ∈ S <;> simp [l, h] at hb
      exact hb.symm
    · intro x c hc
      by_cases h : x ∈ S <;> simp [r, h] at hc
      exact hc.symm
    · intro x
      by_cases h : x ∈ S <;> simp [l, r, h]
    · have eq : (univ.filter fun x => (l x).isSome = true) = S := by
        ext x
        by_cases h : x ∈ S <;> simp [l, h]
      rw [eq, cnt]
    · intro x y b c lt hb hc
      have hx : x ∈ S := by by_contra hn; simp [l, hn] at hb
      have hy : y ∈ S := by by_contra hn; simp [r, hn] at hc
      simp [l, hx] at hb
      simp [r, hy] at hc
      exact ⟨i, hb, hc, valid x hx y hy lt⟩

/-- Pairs are written left part first. The part tags fix that ordering
    uniquely even though the projected graph is undirected. -/
theorem positions (row : I → A) (col : I → D)
    (uniq : ∀ i j, row i = row j → col i = col j → i = j)
    (i j : I) (x y s t : Fin u)
    (eq : ((x,row i),(y,col i)) = ((s,row j),(t,col j))) :
    i = j ∧ x = s ∧ y = t := by
  simp only [Prod.mk.injEq] at eq
  exact ⟨uniq i j eq.1.2 eq.2.2, eq.1.1, eq.2.1⟩

/-- A full clique in the host takes every slot, provided all nonisolated
    vertices have slots and the joined vertices use singleton slots.
    Assign isolates any slot and forbid their incident edges. -/
theorem transversal {V C : Type} [DecidableEq V] [DecidableEq C] [Fintype C]
    (slot : V → C) (E : V → V → Prop)
    (separate : ∀ v w, E v w → slot v ≠ slot w) :
    (∃ S : Finset V, Fintype.card C ≤ S.card ∧
      ∀ v ∈ S, ∀ w ∈ S, v ≠ w → E v w) ↔
    ∃ f : C → V, (∀ c, slot (f c) = c) ∧ ∀ a b, a ≠ b → E (f a) (f b) := by
  constructor
  · rintro ⟨S, big, clique⟩
    have inj : Set.InjOn slot (↑S : Set V) := by
      intro v hv w hw eq
      by_contra ne
      exact separate _ _ (clique v hv w hw ne) eq
    have cover : S.image slot = univ := by
      apply eq_of_subset_of_card_le (subset_univ _)
      rw [card_image_iff.mpr inj, card_univ]
      exact big
    have pick (c : C) : ∃ v ∈ S, slot v = c := by
      apply mem_image.mp
      rw [cover]
      exact mem_univ c
    choose f mem col using pick
    refine ⟨f, col, fun a b ne => clique _ (mem a) _ (mem b) ?_⟩
    intro eq
    exact ne ((col a).symm.trans ((congrArg slot eq).trans (col b)))
  · rintro ⟨f, col, adjacent⟩
    have inj : Function.Injective f := Function.LeftInverse.injective (g := slot) col
    refine ⟨univ.image f, ?_, ?_⟩
    · rw [card_image_of_injective _ inj, card_univ]
    · intro v hv w hw ne
      obtain ⟨a, _, rfl⟩ := mem_image.mp hv
      obtain ⟨b, _, rfl⟩ := mem_image.mp hw
      exact adjacent a b (fun e => ne (congrArg f e))

section Weight
variable {E X : Type} [DecidableEq E]

/-- Fixed includes the first selector edge. D lists all high input
    positions with copy indices, regardless of the enable bits. -/
def stage (fixed : Finset E) (D : Finset X) (put : X → E)
    (gate : ℕ → E) (i : ℕ) :=
  (fixed ∪ D.image put) ∪ (range i).image gate

theorem weight (fixed : Finset E) (D : Finset X) (put : X → E)
    (gate : ℕ → E) (i : ℕ)
    (inj : Function.Injective put)
    (sep : Disjoint fixed (D.image put))
    (fresh : ∀ r < i, gate r ∉ fixed ∪ D.image put)
    (distinct : Set.InjOn gate (↑(range i) : Set ℕ)) :
    (stage fixed D put gate i).card = fixed.card + D.card + i := by
  have dis : Disjoint (fixed ∪ D.image put) ((range i).image gate) := by
    rw [disjoint_left]
    intro e he hg
    obtain ⟨r, hr, rfl⟩ := mem_image.mp hg
    exact fresh r (mem_range.mp hr) he
  rw [stage, card_union_of_disjoint dis, card_union_of_disjoint sep,
    card_image_of_injective _ inj, card_image_iff.mpr distinct, card_range]

theorem activation (fixed : Finset E) (D : Finset X) (put : X → E)
    (gate : ℕ → E) (i : ℕ)
    (fresh : gate i ∉ fixed ∪ D.image put)
    (newEdge : ∀ r < i, gate r ≠ gate i) :
    stage fixed D put gate (i+1) = insert (gate i) (stage fixed D put gate i) ∧
    gate i ∉ stage fixed D put gate i := by
  constructor
  · rw [stage, range_add_one, image_insert, union_insert, stage]
  · intro h
    obtain ⟨r, hr, eq⟩ := mem_image.mp ((mem_union.mp h).resolve_left fresh)
    exact newEdge r (mem_range.mp hr) eq
end Weight

#print axioms weight
#print axioms activation
#print axioms oneCell
#print axioms positions
#print axioms transversal
end Enabled
