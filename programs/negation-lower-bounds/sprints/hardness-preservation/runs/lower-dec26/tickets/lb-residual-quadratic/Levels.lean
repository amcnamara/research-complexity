import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace ScoreTree
open Finset
variable {X : Type} [DecidableEq X]
abbrev Score (X : Type) := Finset X → ℝ

/-- A trace records the identity (10), bounds on the portion plus
    constant at each node, and containment of the subtree labels.
    At constants the set A is empty. -/
inductive Trace (E R : Finset X) :
    Score X → Finset X → Finset X → ℝ → (X → ℝ) → Prop where
  | node (P B : Score X) (Z A : Finset X) (l : ℝ) (u : X → ℝ)
      (p : X → Score X) (z a : X → Finset X) (val : X → X → ℝ)
      (eq : ∀ W, P W = B W + ∑ v ∈ A, if v ∈ W then p v W else 0)
      (pos : ∀ v ∈ A, ∀ W, 0 ≤ p v W)
      (upper : B E ≤ l) (lower : ∀ N, R ⊆ N → l ≤ B N)
      (root : A ⊆ Z) (sub : ∀ v ∈ A, z v ⊆ Z)
      (away : ∀ v ∈ A, v ∉ z v)
      (children : ∀ v ∈ A, Trace E R (p v) (z v) (a v) (u v) (val v)) :
      Trace E R P Z A l u

variable {N E R Z A : Finset X} {P : Score X} {x : X} {l b : ℝ} {u : X → ℝ}

theorem base (h : Trace E R P Z A l u) (back : R ⊆ N) : l ≤ P N := by
  cases h with
  | node P B Z A l u p z a val eq pos upper lower root sub away children =>
    rw [eq]
    apply (lower N back).trans
    exact le_add_of_nonneg_right (sum_nonneg fun i hi => by
      split
      · exact pos i hi _
      · exact le_rfl)

theorem pay (h : Trace E R P Z A l u) (back : R ⊆ N)
    (ha : x ∈ A) (hx : x ∈ N) : l + u x ≤ P N := by
  cases h with
  | node P B Z A l u p z a val eq pos upper lower root sub away children =>
    rw [eq]
    apply add_le_add (lower N back)
    apply (base (children x ha) back).trans
    have raw : (if x ∈ N then p x N else 0) ≤
        ∑ v ∈ A, if v ∈ N then p v N else 0 := by
      apply single_le_sum _ ha
      intro i hi
      split
      · exact pos i hi _
      · exact le_rfl
    simpa only [if_pos hx] using raw

theorem bare (h : Trace E R P Z A l u) (miss : ∀ v ∈ Z, v ∉ E) : P E ≤ l := by
  cases h with
  | node P B Z A l u p z a val eq pos upper lower root sub away children =>
    rw [eq, sum_eq_zero (fun i hi => if_neg (miss i (root hi))), add_zero]
    exact upper

theorem one (h : Trace E R P Z A l u) (solo : ∀ v ∈ Z, v ∈ E → v = x)
    (hx : x ∈ E) : P E ≤ l + if x ∈ A then u x else 0 := by
  cases h with
  | node P B Z A l u p z a val eq pos upper lower root sub away children =>
    rw [eq]
    apply add_le_add upper
    by_cases ha : x ∈ A
    · rw [if_pos ha, sum_eq_single_of_mem x ha, if_pos hx]
      · apply bare (children x ha)
        intro v hv hit
        have same := solo v (sub x ha hv) hit
        exact away x ha (same ▸ hv)
      intro i hi ne
      exact if_neg fun yes => ne (solo i (root hi) yes)
    · rw [if_neg ha, sum_eq_zero]
      intro i hi
      exact if_neg fun yes => ha ((solo i (root hi) yes) ▸ hi)

theorem outside (h : Trace E R P Z A l u) (back : R ⊆ N)
    (hole : ∀ v ∈ E, v ≠ x → v ∈ N) (out : x ∉ Z) :
    P E ≤ P N := by
  induction h with
  | node P B Z A l u p z a val eq pos upper lower root sub away children ih =>
    rw [eq E, eq N]
    apply add_le_add (upper.trans (lower N back))
    apply sum_le_sum
    intro i hi
    by_cases hit : i ∈ E
    · have ne : i ≠ x := fun same => out (same ▸ root hi)
      rw [if_pos hit, if_pos (hole i hit ne)]
      exact ih i hi fun bad => out (sub i hi bad)
    rw [if_neg hit]
    split
    · exact pos i hi _
    · exact le_rfl

/-- Reserved use, or local use with the force, level, or replacement
    alternative at a root point. The ground conditions are on E and R,
    so they can be imposed before the choice of a common loser. -/
def Good (E R : Finset X) (x : X) (P : Score X) (b : ℝ) : Prop :=
  ∃ Z A l u, Trace E R P Z A l u ∧
    ((∃ v ∈ A, v ≠ x ∧ b ≤ l + u v ∧ P (E.erase v) < b) ∨
    ((x ∈ Z → ∀ v ∈ Z, v ∈ E → v = x) ∧
      (x ∈ A → b ≤ P R ∨ l + u x < b ∨ ∃ v ∈ A, v ∈ R ∧ u x ≤ u v)))

theorem keep (mono : Monotone P) (hx : x ∈ E)
    (back : R ⊆ N) (hole : ∀ v ∈ E, v ≠ x → v ∈ N)
    (ok : Good E R x P b) (yes : b ≤ P E) : b ≤ P N := by
  obtain ⟨Z,A,l,u,tr,res | loc⟩ := ok
  · obtain ⟨v,hv,ne,enough,off⟩ := res
    have hit : v ∈ E := by
      by_contra no
      rw [erase_eq_of_not_mem no] at off
      exact (not_lt_of_ge yes) off
    exact enough.trans (pay tr back hv (hole v hit ne))
  by_cases hz : x ∈ Z
  · have le := yes.trans (one tr (loc.1 hz) hx)
    by_cases ha : x ∈ A
    · rw [if_pos ha] at le
      rcases loc.2 ha with force | high | ⟨v,hv,hit,big⟩
      · exact force.trans (mono back)
      · exact False.elim (not_lt_of_ge le high)
      · exact le.trans ((add_le_add_left big l).trans (pay tr back hv (back hit)))
    rw [if_neg ha, add_zero] at le
    exact le.trans (base tr back)
  exact yes.trans (outside tr back hole hz)


/-- In (15) only the upper inequality holds for an arbitrary witness.
    At the background the residual is exact once its cover is forced.
    The two implications can be used on different good events. -/
inductive Chain (E R : Finset X) (sparse forced : Prop) : Score X → ℝ → Prop where
  | stop (c : ℝ) : Chain E R sparse forced (fun _ => c) c
  | next (Q B U : Score X) (a : Finset X) (d l : ℝ)
      (upper : ∀ W, Q W ≤ B W + U W)
      (eq : ∀ W, a ⊆ W → Q W = B W + U W)
      (cap : sparse → B E ≤ d)
      (fire : forced → a ⊆ R ∧ d ≤ B R)
      (rest : Chain E R sparse forced U l) : Chain E R sparse forced Q (d + l)

omit [DecidableEq X] in
theorem chain_level {sparse forced : Prop} (h : Chain E R sparse forced P l) :
    (sparse → P E ≤ l) ∧ (forced → l ≤ P R) := by
  induction h with
  | stop c => exact ⟨fun _ => le_rfl, fun _ => le_rfl⟩
  | next Q B U a d l upper eq cap fire rest ih =>
    constructor
    · exact fun yes => (upper E).trans (add_le_add (cap yes) (ih.1 yes))
    · intro yes
      obtain ⟨sub,le⟩ := fire yes
      rw [eq R sub]
      exact add_le_add le (ih.2 yes)

#print axioms chain_level
#print axioms base
#print axioms pay
#print axioms bare
#print axioms one
#print axioms outside
#print axioms keep
end ScoreTree
