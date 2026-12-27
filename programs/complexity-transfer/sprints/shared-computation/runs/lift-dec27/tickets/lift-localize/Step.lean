import Memory

/-! Local induction at a node, with arbitrary overlapping covers. -/
namespace Localize
open Finset

section Halves
variable {α β : Type} [Fintype α] [Fintype β] [DecidableEq α] [DecidableEq β]

lemma missed {A X : Finset α} (miss : ¬ mass A ≤ 2 * mass (A ∩ X)) :
    (A \ X).Nonempty ∧ mass A ≤ 2 * mass (A \ X) := by
  have eq : mass (A \ X) + mass (A ∩ X) = mass A := by
    unfold mass
    rw [← add_mul, ← Nat.cast_add, card_sdiff_add_card_inter]
  have := nonneg (A ∩ X)
  exact ⟨has_point (by linarith), by linarith⟩

lemma half {A X X' : Finset α} {B Y Y' : Finset β}
    (an : A.Nonempty) (bn : B.Nonempty)
    (cover : ∀ x ∈ A, ∀ y ∈ B, x ∈ X ∧ y ∈ Y ∨ x ∈ X' ∧ y ∈ Y') :
    (mass A ≤ 2 * mass (A ∩ X) ∧ mass B ≤ 2 * mass (B ∩ Y)) ∨
    (mass A ≤ 2 * mass (A ∩ X') ∧ mass B ≤ 2 * mass (B ∩ Y')) := by
  by_cases m : mass A ≤ 2 * mass (A ∩ X)
  · by_cases n : mass B ≤ 2 * mass (B ∩ Y)
    · exact .inl ⟨m,n⟩
    obtain ⟨⟨y,hy⟩,large⟩ := missed n
    have take (a) (ha : a ∈ A) (b) (hb : b ∈ B \ Y) :=
      (cover a ha b (mem_sdiff.mp hb).1).resolve_left (fun h => (mem_sdiff.mp hb).2 h.2)
    right
    obtain ⟨x,hx⟩ := an
    have sub : A ⊆ A ∩ X' := fun a ha => mem_inter.mpr ⟨ha,(take a ha y hy).1⟩
    have sub' : B \ Y ⊆ B ∩ Y' :=
      fun b hb => mem_inter.mpr ⟨(mem_sdiff.mp hb).1,(take x hx b hb).2⟩
    exact ⟨by have := mono sub; have := nonneg A; linarith,
           large.trans (mul_le_mul_of_nonneg_left (mono sub') (by norm_num))⟩
  · obtain ⟨⟨x,hx⟩,large⟩ := missed m
    have take (a) (ha : a ∈ A \ X) (b) (hb : b ∈ B) :=
      (cover a (mem_sdiff.mp ha).1 b hb).resolve_left (fun h => (mem_sdiff.mp ha).2 h.1)
    right
    obtain ⟨y,hy⟩ := bn
    have sub : B ⊆ B ∩ Y' := fun b hb => mem_inter.mpr ⟨hb,(take x hx b hb).2⟩
    have sub' : A \ X ⊆ A ∩ X' :=
      fun a ha => mem_inter.mpr ⟨(mem_sdiff.mp ha).1,(take a ha y hy).1⟩
    exact ⟨large.trans (mul_le_mul_of_nonneg_left (mono sub') (by norm_num)),
           by have := mono sub; have := nonneg B; linarith⟩
end Halves

variable {I M O : Type} {S : Word I → O → Prop} {t : ℕ}
variable {A A' : Finset (Row I M)} {B B' : Finset (Table I M)} {J : Finset I} {a : Word I}

/-- The child memory may depend on the entering row, never on the column. -/
def Good (S : Word I → O → Prop) (t : ℕ) (A : Finset (Row I M)) (B : Finset (Table I M)) :=
  ∀ x ∈ A, ∃ K : Finset I, K.card < t ∧ ∀ y ∈ B, Fits S t K (read x y)

lemma Good.shrink (g : Good S t A B) (xsub : A' ⊆ A) (ysub : B' ⊆ B) :
    Good S t A' B' := by
  intro x hx
  obtain ⟨K,k,ok⟩ := g x (xsub hx)
  exact ⟨K,k,fun y hy => ok y (ysub hy)⟩

variable [Fintype I] [Fintype M] [DecidableEq I] [DecidableEq M] {r h : ℚ}

/-- Spread-to-range implication derived in bound.md from CCC 2025, Lemma 13. -/
def FullRange (I M : Type) [Fintype I] [Fintype M] [DecidableEq I] [DecidableEq M]
    (r h : ℚ) : Prop :=
  ∀ (A : Finset (Row I M)) (B : Finset (Table I M)) (J : Finset I),
    A.Nonempty → Fixed A J → Spread A J (r/2) → h^3 ≤ 2 * mass B →
    ∃ x ∈ A, ∀ z : Word I, ∃ y ∈ B, ∀ i, i ∉ J → read x y i = z i

def Next (S : Word I → O → Prop) (t : ℕ) (A : Finset (Row I M)) (B : Finset (Table I M)) :=
  (∃ o, ∀ x ∈ A, ∀ y ∈ B, S (read x y) o) ∨
  (∃ X ⊆ A, ∃ Y ⊆ B, mass A ≤ 2 * mass X ∧ mass B ≤ 2 * mass Y ∧ Good S t X Y)

theorem state (range : FullRange I M r h) (hr : 0 ≤ r)
    (large : 0 < mass A) (thick : h^3 ≤ mass B) (fixed : Fixed A J) (spread : Spread A J r)
    (small : J.card < t) (memory : ∀ x ∈ A, ∀ y ∈ B, Agree J (read x y) a)
    (step : Next S t A B) : Fits S t J a := by
  rcases step with ⟨o,ok⟩ | ⟨X,xs,Y,ys,m,n,g⟩
  · have sp := thin spread (Subset.refl A) (by linarith)
      (show 0 ≤ r/2 by linarith) (by linarith)
    obtain ⟨x,hx,all⟩ := range A B J (has_point large) fixed sp (by have := nonneg B; linarith)
    refine .leaf small o ?_
    intro z hz
    obtain ⟨y,hy,ext⟩ := all z
    have eq : z = read x y := by
      funext i
      by_cases hi : i ∈ J
      · exact (hz i hi).trans (memory x hx y hy i hi).symm
      · exact (ext i hi).symm
    exact eq.symm ▸ ok x hx y hy
  · have sp := thin spread xs m (show 0 ≤ r/2 by linarith) (by linarith)
    obtain ⟨x,hx,all⟩ := range X Y J (has_point (by linarith))
      (fun u hu v hv => fixed u (xs hu) v (xs hv)) sp (thick.trans n)
    obtain ⟨K,k,ok⟩ := g x hx
    apply transition small k
    intro z hz
    obtain ⟨y,hy,ext⟩ := all z
    refine weaken k (Subset.refl K) ?_ (ok y hy)
    intro i hi
    by_cases ij : i ∈ J
    · exact (hz i (mem_inter.mpr ⟨ij,hi⟩)).trans (memory x (xs hx) y (ys hy) i ij).symm
    · exact (ext i ij).symm

#print axioms half
#print axioms state
end Localize
