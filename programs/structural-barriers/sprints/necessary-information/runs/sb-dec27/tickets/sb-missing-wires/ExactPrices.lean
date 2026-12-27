import Paths
import Merging

/-! Instantiate the two budgets used in the exact lower bound. -/

namespace PartialRead.Paths
open Finset FullRead
open scoped Classical
noncomputable section
variable {V : Type} {n L s k m : ℕ}

def front (A : Finset ℕ) (b : ℕ) := A.filter fun a => (A.filter (· < a)).card < b

theorem front_le (A : Finset ℕ) (b : ℕ) : (front A b).card ≤ b := by
  by_cases h : (front A b).Nonempty
  · let a := (front A b).max' h
    have last := (mem_filter.mp (max'_mem (front A b) h)).2
    have sub : front A b ⊆ insert a (A.filter (· < a)) := by
      intro u hu
      exact mem_insert.mpr ((le_iff_eq_or_lt.mp (le_max' _ _ hu)).imp_right
        fun lt => mem_filter.mpr ⟨(mem_filter.mp hu).1,lt⟩)
    exact (card_le_card sub).trans ((card_insert_le _ _).trans last)
  rw [not_nonempty_iff_eq_empty.mp h, card_empty]
  exact Nat.zero_le _

variable (P : Paths n L s (Addr n) V)

def reach (x : Table n) (v : V) :=
  univ.filter fun i => P.live x i ∧ ∃ t, t ∉ P.H x i ∧ t ≤ P.p x i ∧ P.visit x i t = v

/-- The prefix is the actual set for that index, not a union. Exactness
and the common suffix imply agreement under all fresh completions. -/
structure Prefixes where
  bits : V → Finset (Fin n)
  past : Table n → V → Addr n → Finset (Wire n)
  touched : ∀ x v, ∀ i ∈ P.reach x v, ∀ a ∈ bits v, ∃ d, Sum.inl (d,a) ∈ past x v i
  twice : ∀ x i t, t ∉ P.H x i → t ≤ P.p x i → P.live x i →
    ((P.A x i).filter (· < t)).card ≤ 2*(bits (P.visit x i t)).card
  fresh : ∀ x v, ∀ i ∈ P.reach x v, Sum.inr i ∉ past x v i
  same : ∀ x v, ∀ i ∈ P.reach x v, ∀ j ∈ P.reach x v, ∀ y,
    task (mix (past x v i) (diag i x) y) = task (mix (past x v j) (diag j x) y)

def exactPrices (B : P.Prefixes) (hk : k ≤ m) : P.Prices k m 0 where
  D := fun x v => if m ≤ (B.bits v).card then P.reach x v else ∅
  short := fun x i => front (P.A x i) (2*m)
  cost := by
    intro x v
    split
    · rename_i le
      exact (capacity _ _ _ _ (B.fresh x v) (B.same x v) (B.touched x v)).trans
        (Nat.pow_le_pow_right (by decide) (by omega))
    exact Nat.zero_le _
  count := fun x i => by simpa using front_le (P.A x i) (2*m)
  charge := by
    intro x i live t ht hp a ha ta nxt
    split
    · exact Or.inl (mem_filter.mpr ⟨mem_univ _,live,t,ht,hp,rfl⟩)
    rename_i lt
    have sub : (P.A x i).filter (· < a) ⊆ (P.A x i).filter (· < t) := by
      intro y hy
      obtain ⟨hy,ya⟩ := mem_filter.mp hy
      exact mem_filter.mpr ⟨hy,lt_of_not_ge fun ty => (not_le.mpr ya) (nxt y hy ty)⟩
    exact Or.inr (mem_filter.mpr
      ⟨ha,lt_of_le_of_lt ((card_le_card sub).trans (B.twice x i t ht hp live)) (by omega)⟩)

#print axioms exactPrices
end
end PartialRead.Paths
