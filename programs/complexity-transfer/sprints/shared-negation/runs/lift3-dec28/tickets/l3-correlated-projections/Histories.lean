import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Ring

/- Ordered first-drop comparisons on finite rectangles. -/
namespace Histories

open Finset

variable {A B : Type} [DecidableEq A] [DecidableEq B]

structure Test (A B : Type) where
  high : Finset A
  low : Finset B
  side : Bool

def first : List (Test A B) → A → B → Option Bool
  | [], _, _ => none
  | r :: rs, x, y => if x ∈ r.high ∧ y ∈ r.low then some r.side else first rs x y

def Covered (rs : List (Test A B)) (X : Finset A) (Y : Finset B) : Prop :=
  ∀ x ∈ X, ∀ y ∈ Y, first rs x y ≠ none

theorem shrink (p q : ℕ) (rs : List (Test A B)) (X : Finset A) (Y : Finset B)
    (hx : p * rs.length < X.card) (hy : q * rs.length < Y.card)
    (hc : Covered rs X Y) :
    ∃ U ⊆ X, ∃ V ⊆ Y, p < U.card ∧ q < V.card ∧
      ∃ c, ∀ x ∈ U, ∀ y ∈ V, first rs x y = some c := by
  induction rs generalizing X Y with
  | nil =>
    obtain ⟨x, h⟩ := card_pos.mp (show 0 < X.card by simpa using hx)
    obtain ⟨y, k⟩ := card_pos.mp (show 0 < Y.card by simpa using hy)
    exact (hc x h y k rfl).elim
  | cons r rs ih =>
    rw [List.length_cons, Nat.mul_succ] at hx hy
    by_cases h : (X ∩ r.high).card ≤ p
    · have reduced : p * rs.length < (X \ r.high).card := by
        have := card_sdiff_add_card_inter X r.high
        omega
      have miss (x) (a : x ∈ X \ r.high) (y : B) :
          first (r :: rs) x y = first rs x y := by
        simp [first, (mem_sdiff.mp a).2]
      have cov : Covered rs (X \ r.high) Y := by
        intro x a y b
        rw [← miss x a]
        exact hc x (mem_sdiff.mp a).1 y b
      obtain ⟨U, hu, V, hv, h₁, h₂, c, ht⟩ :=
        ih _ _ reduced (by omega) cov
      refine ⟨U, Subset.trans hu sdiff_subset, V, hv, h₁, h₂, c, ?_⟩
      exact fun x a y b => (miss x (hu a) y).trans (ht x a y b)
    by_cases k : (Y ∩ r.low).card ≤ q
    · have reduced : q * rs.length < (Y \ r.low).card := by
        have := card_sdiff_add_card_inter Y r.low
        omega
      have miss (y) (b : y ∈ Y \ r.low) (x : A) :
          first (r :: rs) x y = first rs x y := by
        simp [first, (mem_sdiff.mp b).2]
      have cov : Covered rs X (Y \ r.low) := by
        intro x a y b
        rw [← miss y b]
        exact hc x a y (mem_sdiff.mp b).1
      obtain ⟨U, hu, V, hv, h₁, h₂, c, ht⟩ :=
        ih _ _ (by omega) reduced cov
      refine ⟨U, hu, V, Subset.trans hv sdiff_subset, h₁, h₂, c, ?_⟩
      exact fun x a y b => (miss y (hv b) x).trans (ht x a y b)
    refine ⟨_, inter_subset_left, _, inter_subset_left, Nat.lt_of_not_le h,
      Nat.lt_of_not_le k, r.side, ?_⟩
    intro x a y b
    simp [first, (mem_inter.mp a).2, (mem_inter.mp b).2]

theorem bound (lists : List (List (Test A B))) (s cap : ℕ)
    (hs : 0 < s) (X : Finset A) (Y : Finset B)
    (F : A → B → Bool)
    (hc : ∀ rs ∈ lists, rs.length ≤ s ∧ Covered rs X Y)
    (sep : ∀ x ∈ X, ∀ y ∈ Y, ∀ z ∈ Y, F x y ≠ F x z →
      ∃ rs ∈ lists, first rs x y ≠ first rs x z)
    (small : ∀ U ⊆ X, ∀ V ⊆ Y, (∀ x ∈ U, ∀ y ∈ V, ∀ z ∈ V, F x y = F x z) →
      U.card * V.card ≤ cap) :
    X.card * Y.card ≤ cap * (s*s)^lists.length := by
  induction lists generalizing X Y with
  | nil =>
    simp only [List.length_nil, pow_zero, mul_one]
    apply small X (Subset.refl _) Y (Subset.refl _)
    intro x a y b z c
    by_contra h
    obtain ⟨_, h', _⟩ := sep x a y b z c h
    simp at h'
  | cons rs more ih =>
    by_cases hx : X.card = 0
    · simp [hx]
    by_cases hy : Y.card = 0
    · simp [hy]
    obtain ⟨hlen, hcov⟩ := hc rs (by simp)
    have room (m : ℕ) (hm : m ≠ 0) : (m - 1) / s * rs.length < m := by
      have := (Nat.mul_le_mul_left ((m - 1) / s) hlen).trans (Nat.div_mul_le_self _ _)
      omega
    obtain ⟨U, hu, V, hv, ux, vy, c, ht⟩ :=
      shrink _ _ rs X Y (room _ hx) (room _ hy) hcov
    have sub : U.card * V.card ≤ cap * (s*s)^more.length := by
      apply ih U V
      · intro r hr
        obtain ⟨l, a⟩ := hc r (List.mem_cons_of_mem _ hr)
        exact ⟨l, fun x h y k => a x (hu h) y (hv k)⟩
      · intro x a y b z d ne
        obtain ⟨r, hr, diff⟩ := sep x (hu a) y (hv b) z (hv d) ne
        rcases List.mem_cons.mp hr with h | h
        · subst r
          exact (diff ((ht x a y b).trans (ht x a z d).symm)).elim
        · exact ⟨r, h, diff⟩
      · exact fun Z hz W hw => small Z (Subset.trans hz hu) W (Subset.trans hw hv)
    have left := (Nat.div_lt_iff_lt_mul hs).mp ux
    have right := (Nat.div_lt_iff_lt_mul hs).mp vy
    calc
      _ ≤ (U.card * s) * (V.card * s) := Nat.mul_le_mul (by omega) (by omega)
      _ = (U.card * V.card) * (s*s) := by ring
      _ ≤ (cap * (s*s)^more.length) * (s*s) := Nat.mul_le_mul_right _ sub
      _ = _ := by rw [List.length_cons, pow_succ, mul_assoc]

#print axioms shrink
#print axioms bound

end Histories
