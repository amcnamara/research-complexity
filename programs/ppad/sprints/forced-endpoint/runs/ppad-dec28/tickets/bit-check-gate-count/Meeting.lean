import Mathlib.Data.Fintype.Sum

namespace Meeting

abbrev Gate := Bool → Bool → Bool
abbrev Wire := Bool → Bool

-- Fix the control pins separately for each test. The table C at the
-- first common gate stays fixed. The later first gate can be blocked
-- by the earlier variable. All unary transformations are allowed.
structure View where
  left : Wire
  right : Wire
  out : Wire
  literal : Wire
  enable : Wire

def View.read (v : View) (c : Gate) (x y : Bool) :=
  v.out (c (v.left x) (v.right (v.enable x && v.literal y)))

def Sensitive (c : Gate) := ∀ x, c x false ≠ c x true

private theorem inj (a : Wire) (h : a false ≠ a true) : Function.Injective a := by
  intro x y e
  cases x <;> cases y
  · rfl
  · exact False.elim (h e)
  · exact False.elim (h e.symm)
  · rfl

private theorem onto (a : Wire) (h : a false ≠ a true) : Function.Surjective a := by
  intro y
  by_cases e : a false = y
  · exact ⟨false,e⟩
  refine ⟨true, ?_⟩
  cases y <;> cases f : a false <;> cases g : a true <;> simp_all

/-- Parity forces both rows of the meeting table to distinguish y. -/
theorem parity (v : View) (c : Gate)
    (eq : ∀ x y, v.read c x y = (x ^^ y)) : Sensitive c := by
  have openY (x : Bool) : v.enable x = true := by
    have diff : v.read c x false ≠ v.read c x true := by
      rw [eq, eq]
      cases x <;> decide
    cases e : v.enable x <;> simp_all [View.read]
  have left : v.left false ≠ v.left true := by
    intro h
    have a := eq false false
    have b := eq true false
    simp [View.read, openY, h] at a b
    exact Bool.false_ne_true (a.symm.trans b)
  intro i same
  obtain ⟨x,rfl⟩ := onto v.left left i
  have fixed (b : Bool) : c (v.left x) b = c (v.left x) true := by
    cases b
    · exact same
    · rfl
  have e : v.read c x false = v.read c x true := by
    simp only [View.read, fixed]
  rw [eq, eq] at e
  cases x <;> contradiction

/-- In a triple the third first gate is later than both others.
Thus enable depends only on x. Blocking y at x loses sensitivity
when the third input is !x. At the forcing value z of the third input
the cut leaves the two unary paths and the same meeting table c. -/
def Triple (c : Gate) : Prop :=
  ∃ (v : View) (z : Bool),
    (∀ x w : Bool, v.enable x = false →
      (false && (x ^^ w)) = (true && (x ^^ w))) ∧
    (∀ x y : Bool, v.read c x y = (y && (x ^^ z)))

theorem conflict (c : Gate) (par : ∃ v : View, ∀ x y, v.read c x y = (x ^^ y))
    (tr : Triple c) : False := by
  obtain ⟨p,hp⟩ := par
  obtain ⟨v,z,blocked,eq⟩ := tr
  have openY (x : Bool) : v.enable x = true := by
    cases a : v.enable x with
    | true => rfl
    | false =>
      have e := blocked x (!x) a
      cases x <;> contradiction
  let r : Wire := fun y => v.right (v.literal y)
  have form (x y : Bool) : v.out (c (v.left x) (r y)) = (y && (x ^^ z)) := by
    simpa [View.read, r, openY] using eq x y
  have varies : v.out (c (v.left (!z)) (r false)) ≠ v.out (c (v.left (!z)) (r true)) := by
    rw [form, form]
    cases z <;> decide
  have hr : r false ≠ r true := fun h => varies (by rw [h])
  have ho : v.out false ≠ v.out true := by
    intro e
    apply varies
    cases c (v.left (!z)) (r false) <;> cases c (v.left (!z)) (r true) <;> simp [e]
  apply hr
  apply inj (c (v.left z)) (parity p c hp _)
  apply inj v.out ho
  rw [form, form]
  cases z <;> rfl

/-- Number the first gates topologically. The last one supplies a
single third input for every pair outside its own row. A row uses
at most 2*r slots. Stops are either free splits or the output. -/
theorem stops (s r d : ℕ) (hs : 2 ≤ s)
    (row : Fin s → ℕ) (slot : Fin s → Fin (2*r))
    (distinct : ∀ i j, row i = row j → slot i = slot j → i = j)
    (stop : Fin s → Fin (d+1))
    (meet : ∀ i j l, i < j → j < l → row i ≠ row l → row j ≠ row l →
      stop i = stop j → ∃ c : Gate, (∃ v : View, ∀ x y, v.read c x y = (x ^^ y)) ∧
        Triple c) :
    s ≤ d+1+2*r := by
  let l : Fin s := ⟨s-1,by omega⟩
  have earlier (j : Fin s) (h : row j ≠ row l) : j < l := by
    have : j ≠ l := fun e => h (congrArg row e)
    have endval : l.val = s-1 := rfl
    omega
  have separate (i j : Fin s) (a : row i ≠ row l) (b : row j ≠ row l)
      (e : stop i = stop j) : ¬ i < j := by
    intro lt
    obtain ⟨c,p,t⟩ := meet i j l lt (earlier j b) a b e
    exact conflict c p t
  let idAt : Fin s → Fin (d+1) ⊕ Fin (2*r) :=
    fun i => if row i = row l then Sum.inr (slot i) else Sum.inl (stop i)
  have faithful : Function.Injective idAt := by
    intro i j e
    by_cases a : row i = row l <;> by_cases b : row j = row l <;>
      simp [idAt, a, b] at e
    · exact distinct i j (a.trans b.symm) e
    · have f := separate i j a b e
      have g := separate j i b a e.symm
      omega
  simpa using Fintype.card_le_of_injective idAt faithful

/-- h excludes the s first gates. All edge counts here are physical. -/
theorem charge (n s r d h g : ℕ) (surv : s ≤ n)
    (elim : 2*n + 3*(n-s) ≤ g)
    (many : 2 ≤ s → s ≤ d+1+2*r ∧ s+h-1+d ≤ 2*h ∧ 2*n+3*(n-s)+s+h ≤ g)
    (hr : 1 ≤ r) : 5*n ≤ g+4*r+2 := by
  by_cases hs : 2 ≤ s
  · specialize many hs
    omega
  · omega

#print axioms parity
#print axioms conflict
#print axioms stops
#print axioms charge

end Meeting
