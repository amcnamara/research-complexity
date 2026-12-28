import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Finset.Max

/-! The coordinates are whole positive factors. A coordinate may take any
positive value including a greatest choice. Only replacements by that choice
need be monotone. The integer p is the prefix of actual NOT inputs. -/
namespace PositiveFixing
open Finset
variable {ι : Type*} [Fintype ι] {A : ι → Type*}
    (top : ∀ i, A i) (p : (∀ i, A i) → ℕ)
open scoped Classical

noncomputable def support (x : ∀ i, A i) : Finset ι :=
  univ.filter (fun i => x i ≠ top i)

def agrees (S : Finset ι) (x y : ∀ i, A i) := ∀ i ∈ S, x i = y i

def ordered : Prop :=
  ∀ x y, (∀ i, x i = y i ∨ y i = top i) → p x ≤ p y

def hits (x : ∀ i, A i) (T : Finset ι) : Prop :=
  ∀ y, agrees (support top x) y x → p y < p x → ∃ i ∈ T, y i ≠ x i

theorem down (mono : ordered top p) (x y : ∀ i, A i)
    (eq : agrees (support top x) y x) : p y ≤ p x := by
  apply mono
  intro i
  by_cases h : x i = top i
  · exact Or.inr h
  exact Or.inl (eq i (mem_filter.mpr ⟨mem_univ _, h⟩))

/-- Fixing S to values from x is enough iff one can use exactly the
non-top part of these assignments and use the rest as a transversal. -/
theorem exactCost (mono : ordered top p) (S : Finset ι) (c : ℕ) :
    (∃ x, ∀ y, agrees S y x → p y = c) ↔
    ∃ x, support top x ⊆ S ∧ p x = c ∧ hits top p x (S \ support top x) := by
  constructor
  · rintro ⟨z, fixed⟩
    let x : ∀ i, A i := fun i => if i ∈ S then z i else top i
    have eq : agrees S x z := fun _ hi => if_pos hi
    have sub : support top x ⊆ S := by
      intro i hi
      by_contra hn
      exact (mem_filter.mp hi).2 (if_neg hn)
    refine ⟨x, sub, fixed _ eq, ?_⟩
    intro y hy small
    by_contra no
    have same : agrees S y z := by
      intro i hi
      refine Eq.trans ?_ (eq i hi)
      by_cases h : i ∈ support top x
      · exact hy i h
      exact by_contra fun ne => no ⟨i, mem_sdiff.mpr ⟨hi, h⟩, ne⟩
    rw [fixed _ same, fixed _ eq] at small
    exact Nat.lt_irrefl _ small
  · rintro ⟨x, sub, rfl, cover⟩
    refine ⟨x, ?_⟩
    intro y hy
    have same : agrees (support top x) y x := fun i hi => hy i (sub hi)
    refine (down top p mono x y same).eq_or_lt.resolve_right ?_
    intro small
    obtain ⟨i, hi, ne⟩ := cover _ same small
    exact ne (hy i (mem_sdiff.mp hi).1)

/-- q successive strict decreases are impossible below q. -/
theorem plateau (f : ℕ → ℕ) (q : ℕ) (bound : f 0 < q) :
    ∃ i < q, f i ≤ f (i+1) := by
  by_contra no
  have chain (n : ℕ) (le : n ≤ q) : f n + n ≤ f 0 := by
    induction n with
    | zero => simp
    | succ n ih =>
      have before := ih (by omega)
      have after : f (n+1) < f n := Nat.lt_of_not_le (fun h => no ⟨n, le, h⟩)
      omega
  have := chain q le_rfl
  omega

/-- A single restriction retains m completely free coordinates. -/
theorem freeProduct [∀ i, Fintype (A i)] (mono : ordered top p)
    (q m : ℕ) (bound : ∀ x, p x < q) (room : q * m ≤ Fintype.card ι) :
    ∃ (U : Finset ι) (x : ∀ i, A i), U.card = m ∧
      ∀ y, agrees (univ \ U) y x → p y = p x := by
  have opt (i : ℕ) : ∃ x, (support top x).card ≤ i * m ∧
      ∀ y, (support top y).card ≤ i * m → p x ≤ p y := by
    let C := univ.filter (fun y => (support top y).card ≤ i * m)
    have has : C.Nonempty := ⟨top, by simp [C, support]⟩
    obtain ⟨x, hx, best⟩ := exists_min_image C p has
    exact ⟨x, (mem_filter.mp hx).2, fun y hy => best _ (mem_filter.mpr ⟨mem_univ _, hy⟩)⟩
  choose witness size least using opt
  obtain ⟨i, hi, step⟩ := plateau (fun i => p (witness i)) q (bound _)
  let S := support top (witness i)
  have avail : m ≤ (univ \ S).card := by
    rw [card_sdiff (subset_univ _), card_univ]
    have hs : S.card ≤ i*m := size _
    have count := (Nat.mul_le_mul_right m hi).trans room
    rw [Nat.succ_mul] at count
    omega
  obtain ⟨U, sub, n⟩ := exists_subset_card_eq avail
  refine ⟨U, witness i, n, ?_⟩
  intro y agreement
  have same : agrees S y (witness i) := by
    intro l hl
    exact agreement l (mem_sdiff.mpr ⟨mem_univ _, fun hu => (mem_sdiff.mp (sub hu)).2 hl⟩)
  have small : support top y ⊆ S ∪ U := by
    intro l hl
    by_cases hu : l ∈ U
    · exact mem_union_right _ hu
    apply mem_union_left
    have e := agreement l (mem_sdiff.mpr ⟨mem_univ _, hu⟩)
    exact mem_filter.mpr ⟨mem_univ _, e ▸ (mem_filter.mp hl).2⟩
  have hs : (support top y).card ≤ (i+1)*m := by
    rw [Nat.succ_mul]
    exact (card_le_card small).trans ((card_union_le _ _).trans
      (Nat.add_le_add (size i) n.le))
  exact le_antisymm (down top p mono _ _ same) (step.trans (least _ _ hs))

#print axioms exactCost
#print axioms plateau
#print axioms freeProduct
end PositiveFixing
