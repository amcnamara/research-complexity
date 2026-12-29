import Std

/- A path segment determined by a fixed map and a start.
   The other map checks every step. This applies in either direction. -/
namespace Segments
variable {V : Type}

def endAt (f : V → V) (x : V) : Nat → V
  | 0 => x
  | n+1 => endAt f (f x) n

def valid (f g : V → V) (x : V) : Nat → Prop
  | 0 => True
  | n+1 => g (f x) = x ∧ valid f g (f x) n

def cost (c : V → Bool) (f : V → V) (x : V) : Nat → Nat
  | 0 => 0
  | n+1 => (if c x = c (f x) then 0 else 1) + cost c f (f x) n

def respects (p q t : V → V) := ∀ x, p x = q x → t x = p x

theorem records {I : Type} {p q t : V → (I → Bool)}
    (h : ∀ i, (∀ x, t x i = p x i) ∨ (∀ x, t x i = q x i)) :
    ∀ x, p x = q x → t x = p x := by
  intro x he
  funext i
  rcases h i with left | right
  · exact left x
  · rw [right, he]

theorem mix {f p q t : V → V} {x : V} {m n : Nat}
    (h : respects p q t) (le : m ≤ n)
    (one : valid f p x m) (two : valid f q x n) : valid f t x m := by
  induction m generalizing n x with
  | zero => trivial
  | succ m ih =>
    cases n with
    | zero => omega
    | succ n =>
      obtain ⟨a,b⟩ := one
      obtain ⟨d,e⟩ := two
      exact ⟨(h (f x) (a.trans d.symm)).trans a, ih (by omega) b e⟩

-- A common segment witness suffices even when the two lengths differ.
def witness (c : V → Bool) (f g : V → V) (x : V) (T : Nat) (last : V → Prop) :=
  ∃ n, valid f g x n ∧ cost c f x n = T ∧ last (endAt f x n)

theorem recombine {c : V → Bool} {f p q t : V → V} {x : V} {T : Nat}
    {last : V → Prop} (h : respects p q t)
    (one : witness c f p x T last) (two : witness c f q x T last) :
    witness c f t x T last := by
  obtain ⟨m,a,b⟩ := one
  obtain ⟨n,d,e⟩ := two
  by_cases le : m ≤ n
  · exact ⟨m,mix h le a d,b⟩
  · have flip : respects q p t := fun z eq => (h z eq.symm).trans eq.symm
    exact ⟨n,mix flip (by omega) d a,e⟩

-- Taking f to be the fixed predecessor and last to mean arrival at
-- zero, the witnesses on the equality diagonal have distinct starts.
theorem distinct {I : Type} {c : V → Bool} {f : V → V} {g : I → V → V}
    {T : Nat} {last : V → Prop} (point : I → V)
    (good : ∀ i, witness c f (g i) (point i) T last)
    (off : ∀ i j, i ≠ j → ∃ t, respects (g i) (g j) t ∧
      ∀ x, ¬witness c f t x T last) :
    ∀ i j, point i = point j → i = j := by
  intro i j hh
  apply Classical.byContradiction
  intro ne
  obtain ⟨t,h,bad⟩ := off i j ne
  have a := good i
  rw [hh] at a
  exact bad _ (recombine h a (good j))

#print axioms records
#print axioms mix
#print axioms recombine
#print axioms distinct
end Segments
