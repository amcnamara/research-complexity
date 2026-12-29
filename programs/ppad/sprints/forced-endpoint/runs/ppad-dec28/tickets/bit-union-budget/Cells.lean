import Std

namespace UnionBudget

abbrev Cell (X : Type) := X × X
variable {X : Type}

def edge (p q : Cell X) : Prop := p.1 ≠ q.1 ∧ p.2 ≠ q.2

def wide (F : Cell X → Prop) : Prop :=
  (∃ p, F p) ∧
  (∀ i j, ∃ p, F p ∧ p.1 ≠ i ∧ p.1 ≠ j) ∧
  (∀ i j, ∃ p, F p ∧ p.2 ≠ i ∧ p.2 ≠ j)

theorem start {F : Cell X → Prop} (w : wide F) :
    ∃ p q, F p ∧ F q ∧ edge p q := by
  obtain ⟨⟨a, ha⟩, rows, cols⟩ := w
  obtain ⟨p, hp, pr, _⟩ := rows a.1 a.1
  obtain ⟨q, hq, qr, qc⟩ := cols a.2 p.2
  by_cases e : q.1 = a.1
  · exact ⟨p, q, hp, hq, e.symm ▸ pr, Ne.symm qc⟩
  · exact ⟨q, a, hq, ha, e, qr⟩

-- K can be any marked set closed under edges inside F, containing
-- both ends of the initial edge. This includes a completed tree traversal.
theorem exception {F K : Cell X → Prop} (w : wide F)
    {a b : Cell X} (ab : edge a b) (ka : K a) (kb : K b)
    (closed : ∀ p q, K p → F q → edge p q → K q)
    {u v : Cell X} (fu : F u) (fv : F v) (nu : ¬ K u) (nv : ¬ K v) :
    u = v := by
  have cross : ∀ x, F x → ¬ K x →
      (x.1 = a.1 ∧ x.2 = b.2) ∨ (x.1 = b.1 ∧ x.2 = a.2) := by
    intro x fx nx
    by_cases eq : x.1 = a.1
    · left
      refine ⟨eq, ?_⟩
      refine Classical.byContradiction fun ne => ?_
      exact nx (closed b x kb fx ⟨Ne.symm (eq.symm ▸ ab.1), Ne.symm ne⟩)
    · have col : x.2 = a.2 := by
        refine Classical.byContradiction fun ne => ?_
        exact nx (closed a x ka fx ⟨Ne.symm eq, Ne.symm ne⟩)
      right
      refine ⟨?_, col⟩
      refine Classical.byContradiction fun ne => ?_
      exact nx (closed b x kb fx ⟨Ne.symm ne, Ne.symm (col.symm ▸ ab.2)⟩)
  obtain ⟨z, fz, zr, zs⟩ := w.2.1 a.1 b.1
  have kz : K z := by
    refine Classical.byContradiction fun nz => ?_
    rcases cross z fz nz with h | h
    · exact zr h.1
    · exact zs h.1
  have col : ∀ x, F x → ¬ K x → x.2 = z.2 := by
    intro x fx nx
    have dif : z.1 ≠ x.1 := by
      rcases cross x fx nx with h | h
      · exact fun e => zr (e.trans h.1)
      · exact fun e => zs (e.trans h.1)
    refine Classical.byContradiction fun ne => ?_
    exact nx (closed z x kz fx ⟨dif, Ne.symm ne⟩)
  have eq := (col u fu nu).trans (col v fv nv).symm
  apply Prod.ext _ eq
  rcases cross u fu nu with hu | hu <;> rcases cross v fv nv with hv | hv
  · exact hu.1.trans hv.1.symm
  · exact (ab.2 (hv.2.symm.trans (eq.symm.trans hu.2))).elim
  · exact (ab.2 (hu.2.symm.trans (eq.trans hv.2))).elim
  · exact hu.1.trans hv.1.symm

-- A true cell that is still nonisolated after a deletion was
-- nonisolated previously, so keeps every previously certified block.
def active (F : Cell X → Prop) (x : Cell X) : Prop :=
  F x ∧ ∃ z, F z ∧ edge x z

theorem retain {F G : Cell X → Prop} (sub : ∀ x, G x → F x)
    (x : Cell X) (P : Prop) (known : active F x → P) : active G x → P := by
  rintro ⟨gx, z, gz, adj⟩
  exact known ⟨sub x gx, z, sub z gz, adj⟩

def says (y a b c : Bool) := y = a ∨ y = b ∨ y = c

section
variable [DecidableEq X]

-- The given disjunction comes from Dialogue.pairReply on a nonempty block.
theorem root {p q x : Cell X} (adj : edge p q) (P : Prop) (y : Bool)
    (answer : P ∨ y = decide (x.1 ≠ p.1) ∨ y = decide (x.2 ≠ p.2)) :
    x = (if y then p else q) → P := by
  cases y <;> intro hx <;> simp at hx <;> subst x
  · simpa [Ne.symm adj.1, Ne.symm adj.2] using answer
  · simpa using answer

-- If the bit is true, delete the parent. Otherwise mark the child.
theorem transfer {p q x : Cell X} (adj : edge p q) (P : Prop)
    [Decidable P] (parent : x = p → P) (y : Bool)
    (answer : says y (decide (¬ P)) (decide (x.1 ≠ p.1)) (decide (x.2 ≠ p.2))) :
    (y = true → x ≠ p) ∧ (y = false → x = q → P) := by
  constructor
  · intro hy e
    have h := parent e
    subst x
    simp [says,hy,h] at answer
  · intro hy e
    subst x
    refine Classical.byContradiction fun bad => ?_
    simp [says,hy,bad,Ne.symm adj.1,Ne.symm adj.2] at answer

end

-- Once the next block is true at every marked cell, no unmarked
-- neighbor remains. Hence it is true at every nonisolated live cell.
theorem complete {F K : Cell X → Prop} (w : wide F) {a b : Cell X}
    (ab : edge a b) (ka : K a) (kb : K b)
    (closed : ∀ p q, K p → F q → edge p q → K q)
    {x : Cell X} {P : Prop} (ok : K x → P) (live : active F x) : P := by
  obtain ⟨fx, z, fz, adj⟩ := live
  apply ok
  refine Classical.byContradiction fun nx => ?_
  have nz : ¬ K z := fun kz => nx (closed z x kz fx ⟨Ne.symm adj.1, Ne.symm adj.2⟩)
  have e := exception w ab ka kb closed fx fz nx nz
  exact adj.1 (congrArg Prod.fst e)

#print axioms start
#print axioms exception
#print axioms retain
#print axioms root
#print axioms transfer
#print axioms complete

end UnionBudget
