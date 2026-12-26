import CslibFrontier.Computability.Circuit.Boolean.Inversion.Decrease
import CslibFrontier.Computability.Circuit.Boolean.SparseWindow

/-!
Ranks in disjoint intervals. The block index need only be monotone.
The size analysis in the note uses consecutive Hamming intervals.
-/

open Cslib Cslib.Circuits.Boolean

namespace BandRank

noncomputable section
variable {n : ℕ} (f : BitString n → Bool) (block : BitString n → ℕ)

def clip (i : ℕ) (x : BitString n) : Bool :=
  if block x < i then false else if i < block x then true else f x

theorem clip_decrease (ord : Monotone block) (i : ℕ) :
    decrease (clip f block i) ≤ decrease f := by
  have h := isDescentRank_decreaseTo f
  refine decrease_le_of_descentRank (rank := decreaseTo f)
    ⟨h.monotone, ?_⟩ (decreaseTo_le_decrease f)
  intro x y le eq
  have incl := ord (show x ≤ y from le)
  have same := h.preserves_eq le eq
  unfold clip
  split_ifs <;> first | exact Bool.false_le _ | exact Bool.le_true _ | exact same | omega

variable (base : ℕ → ℕ)

def rank (x : BitString n) : ℕ :=
  base (block x) + decreaseTo (clip f block (block x)) x

def score (x : BitString n) : ℕ := 2 * rank f block base x + (f x).toNat

def Fits : Prop :=
  ∀ x, base (block x) + decrease (clip f block (block x)) < base (block x + 1)

theorem range (fits : Fits f block base) (x : BitString n) :
    base (block x) ≤ rank f block base x ∧ rank f block base x < base (block x + 1) := by
  refine ⟨Nat.le_add_right _ _, ?_⟩
  exact lt_of_le_of_lt (Nat.add_le_add_left (decreaseTo_le_decrease _ _) _) (fits x)

theorem ordered (ord : Monotone block) (step : Monotone base) (fits : Fits f block base) :
    IsDescentRank id f (rank f block base) := by
  have pair (x y : BitString n) (le : x ≤ y) :
      rank f block base x < rank f block base y ∨
      (rank f block base x = rank f block base y ∧ f x ≤ f y) := by
    rcases (ord le).lt_or_eq with lt | eq
    · exact Or.inl (lt_of_lt_of_le (range f block base fits x).2
        ((step lt).trans (range f block base fits y).1))
    · have h := isDescentRank_decreaseTo (clip f block (block x))
      rcases (h.monotone le).lt_or_eq with lt | same
      · left
        unfold rank
        rw [← eq]
        exact Nat.add_lt_add_left lt _
      · right
        refine ⟨?_, ?_⟩
        · unfold rank
          rw [← eq, same]
        · simpa [clip, eq] using h.preserves_eq le same
  constructor
  · intro x y le
    rcases pair x y le with lt | ⟨eq, _⟩
    · exact lt.le
    · exact eq.le
  · intro x y le same
    exact ((pair x y le).resolve_left (not_lt_of_ge same.ge)).2

theorem score_mono (ord : Monotone block) (step : Monotone base)
    (fits : Fits f block base) : Monotone (score f block base) := by
  have h := ordered f block base ord step fits
  intro x y le
  unfold score
  rcases (h.monotone le).lt_or_eq with lt | same
  · cases f x <;> cases f y <;> simp only [Bool.toNat_false, Bool.toNat_true] <;> omega
  · exact Nat.add_le_add (by rw [same]) (Bool.toNat_le_toNat (h.preserves_eq le same))

/-- A cut assigned to a block needs only that block's local computation. -/
theorem cut (step : Monotone base) (fits : Fits f block base)
    (i k : ℕ) (lo : 2 * base i ≤ k) (hi : k < 2 * base (i + 1)) (x : BitString n) :
    (k ≤ score f block base x) ↔
    (i < block x ∨ (block x = i ∧
      k ≤ 2 * (base i + decreaseTo (clip f block i) x) + (f x).toNat)) := by
  have h := range f block base fits x
  have hb : (f x).toNat ≤ 1 := by cases f x <;> decide
  unfold score
  rcases lt_trichotomy (block x) i with lt | eq | gt
  · have := step (show block x + 1 ≤ i from lt)
    omega
  · simp [rank, eq]
  · have := step (show i + 1 ≤ block x from gt)
    omega

/-- One positive term and the complement of the next rank boundary suffice. -/
theorem decode (x : BitString n) (K : ℕ) (h : rank f block base x < K) :
    f x = true ↔ ∃ t < K, 2 * t + 1 ≤ score f block base x ∧ score f block base x < 2 * t + 2 := by
  unfold score
  constructor
  · intro hx
    exact ⟨rank f block base x, h, by simp [hx], by simp [hx]⟩
  · rintro ⟨t, _, lo, hi⟩
    cases hx : f x
    · rw [hx, Bool.toNat_false] at lo hi
      omega
    · rfl

/-- A signed gate computation is monotone in its negative input wires when
the positive wires are fixed. These two one-sided tests suffice to replace them. -/
theorem replace_rails {x z : BitString n} (g : BitString n → Bool) (inc : Monotone g)
    (yes : g (fun i => !(x i)) = true → ∀ i, x i = false → z i = true)
    (no : g (fun i => !(x i)) = false → ∀ i, x i = true → z i = false) :
    g z = g (fun i => !(x i)) := by
  cases e : g (fun i => !(x i)) with
  | true =>
    have le : (fun i => !(x i)) ≤ z := by
      intro i
      change (!(x i)) ≤ z i
      cases h : x i
      · simp [yes e i h]
      · exact Bool.false_le _
    exact Bool.le_iff_imp.mp (inc le) e
  | false =>
    have le : z ≤ (fun i => !(x i)) := by
      intro i
      change z i ≤ !(x i)
      cases h : x i
      · exact Bool.le_true _
      · simp [no e i h]
    exact le_antisymm ((inc le).trans e.le) (Bool.false_le _)

#print axioms replace_rails
#print axioms clip_decrease
#print axioms range
#print axioms ordered
#print axioms score_mono
#print axioms cut
#print axioms decode
#print axioms MarkovFischer.SparseWindow.Color.exists_coloredBand

end
end BandRank
