import Mathlib.Data.Fintype.BigOperators

/- Ordered one-bit readers. Edges account for every earlier answer that
   may affect a test, including choices made in the control circuit. -/
namespace ReaderTransfer

structure Network (E : Type) (q : ℕ) where
  raw : Fin q → E → Prop
  edge : Fin q → Fin q → Prop
  earlier : ∀ {j i}, edge j i → j < i
  run : (E → Bool) → Fin q → Bool
  step : ∀ x y i, (∀ e, raw i e → x e = y e) →
    (∀ j, edge j i → run x j = run y j) → run x i = run y i

variable {E G : Type} {q : ℕ} (A : Network E q)
  (group : Fin q → G) (cone : G → Fin q → Prop)

def expanded (g : G) (e : E) : Prop :=
  ∃ j, cone g j ∧ A.raw j e

/-- A group is a fixed tuple of functions of the expanded support. -/
theorem localTuple (g : G) (roots : ∀ i, cone (group i) i)
    (closed : ∀ i j, cone g i → A.edge j i → cone g j)
    (x y : E → Bool) (agree : ∀ e, expanded A cone g e → x e = y e)
    (i : Fin q) (mem : group i = g) : A.run x i = A.run y i := by
  have all : ∀ k, cone g k → A.run x k = A.run y k := by
    intro k
    induction k using WellFoundedLT.induction with
    | ind k ih =>
      intro hk
      exact A.step x y k (fun e h => agree e ⟨k, hk, h⟩)
        (fun j h => ih j (A.earlier h) (closed k j hk h))
  exact all i (mem ▸ roots i)

/-- The two marking requirements preserve the exact incident groups
    of each surviving position for every observed expanded tuple. -/
theorem exactIncidence (roots : ∀ i, cone (group i) i)
    (mark : G → Prop) (S : E → Prop)
    (pos : ∀ e, S e → ∀ i, A.raw i e → mark (group i))
    (neg : ∀ g, mark g → ∀ i, cone g i → group i ≠ g → ¬mark (group i))
    (g : G) (hg : mark g) (e : E) (he : S e) :
    expanded A cone g e ↔ ∃ i, group i = g ∧ A.raw i e := by
  constructor
  · rintro ⟨i, hc, hr⟩
    have h : group i = g := by
      by_contra bad
      exact neg g hg i hc bad (pos e he i hr)
    exact ⟨i, h, hr⟩
  · rintro ⟨i, h, hr⟩
    exact ⟨i, h ▸ roots i, hr⟩

/-- Restrict observations to the groups touching S. Agreement need
    only cover tables that differ inside S. Unseen gates can have
    arbitrarily long histories and arbitrary fanout. -/
theorem liftCollision (S : E → Prop) (seen : G → Prop)
    (cover : ∀ e, S e → ∀ i, A.raw i e → seen (group i))
    (x y : E → Bool) (off : ∀ e, ¬S e → x e = y e)
    (hit : ∀ i, seen (group i) → A.run x i = A.run y i) :
    A.run x = A.run y := by
  funext i
  induction i using WellFoundedLT.induction with
  | ind i ih =>
    by_cases hi : seen (group i)
    · exact hit i hi
    · exact A.step x y i (fun e h => off e (fun hs => hi (cover e hs i h)))
        (fun j h => ih j (A.earlier h))

#print axioms localTuple
#print axioms exactIncidence
#print axioms liftCollision

end ReaderTransfer
