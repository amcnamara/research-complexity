import Std

/-!
Represent an undirected graph by one pair per edge, in either direction.
The graph-specific premise is connectivity of the union, in the cut
definition. No degree assumption or path finding procedure is needed.
-/

namespace SixCut
variable {V : Type}
abbrev Side (V : Type) := V → Bool
abbrev Edges (V : Type) := List (V × V)

def join (A B : Side V) : Side V := fun x => A x || B x

def boundary (A : Side V) (e : V × V) : Nat :=
  if A e.1 = A e.2 then 0 else 1

def within (A U : Side V) (e : V × V) : Nat :=
  if U e.1 && U e.2 then boundary A e else 0

def cut (g : Edges V) (A : Side V) : Nat := (g.map (boundary A)).sum
def inner (g : Edges V) (A U : Side V) : Nat := (g.map (within A U)).sum

def Connected (g : Edges V) (U : Side V) : Prop :=
  ∀ A : Side V, (∀ x, A x = true → U x = true) →
    (∃ x, A x = true) → A ≠ U → 0 < inner g A U

private theorem oneEdge (A B : Side V) (e : V × V) :
    boundary (join A B) e + within A (join A B) e + within B (join A B) e ≤
    boundary A e + boundary B e := by
  unfold within boundary join
  cases A e.1 <;> cases A e.2 <;> cases B e.1 <;> cases B e.2 <;> decide

theorem charge (g : Edges V) (A B : Side V) :
    cut g (join A B) + inner g A (join A B) + inner g B (join A B) ≤
    cut g A + cut g B := by
  unfold cut inner
  induction g with
  | nil => simp
  | cons e g ih =>
    have h := oneEdge A B e
    simp only [List.map_cons, List.sum_cons]
    omega

theorem merge (g : Edges V) (A B : Side V)
    (ha : ∃ x, A x = true) (hb : ∃ x, B x = true)
    (ca : cut g A ≤ 2) (cb : cut g B ≤ 2)
    (h : Connected g (join A B)) : cut g (join A B) ≤ 2 := by
  by_cases a : A = join A B
  · exact a ▸ ca
  by_cases b : B = join A B
  · exact b ▸ cb
  have ia := h A (fun x hx => by simp [join, hx]) ha a
  have ib := h B (fun x hx => by simp [join, hx]) hb b
  have c := charge g A B
  omega

/-- A connected order is supplied by any spanning tree of the touching regions. -/
inductive Built (g : Edges V) : Side V → Prop where
  | first (A : Side V) (nonempty : ∃ x, A x = true) (small : cut g A ≤ 2) : Built g A
  | add (A B : Side V) (prior : Built g A) (nonempty : ∃ x, B x = true)
      (small : cut g B ≤ 2) (connected : Connected g (join A B)) : Built g (join A B)

theorem unionCut {g : Edges V} {U : Side V} (h : Built g U) :
    (∃ x, U x = true) ∧ cut g U ≤ 2 := by
  induction h with
  | first _ ne sm => exact ⟨ne, sm⟩
  | add A B _ ne sm conn ih =>
    refine ⟨?_, merge g A B ih.1 ne ih.2 sm conn⟩
    obtain ⟨x, hx⟩ := ne
    exact ⟨x, by simp [join, hx]⟩

#print axioms charge
#print axioms merge
#print axioms unionCut
end SixCut
