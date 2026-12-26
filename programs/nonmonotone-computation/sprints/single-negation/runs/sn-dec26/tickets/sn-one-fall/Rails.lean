import Std

namespace Rails

/-- A box may have gaps in its attained lengths. Both endpoints are attained. -/
theorem evenBox {m n : Nat} {T : Nat → Prop} (lo : T m) (hi : T n)
    (bound : ∀ x, T x → m ≤ x ∧ x ≤ n)
    (rigid : m % 2 = 1 → n % 2 = 1 → m = n) :
    (∃ x, T x ∧ x % 2 = 0) ↔ (∃ k, m ≤ 2*k ∧ 2*k ≤ n) := by
  constructor
  · rintro ⟨x,tx,e⟩
    have := bound x tx
    exact ⟨x/2, by omega, by omega⟩
  · rintro ⟨k,le,ge⟩
    by_cases a : m % 2 = 0
    · exact ⟨_,lo,a⟩
    by_cases b : n % 2 = 0
    · exact ⟨_,hi,b⟩
    have := rigid (by omega) (by omega)
    omega

/-- Compare a length with the odd length at the bottom of an
    increasing substitution. -/
theorem projection {m n : Nat} (le : m ≤ n) (a : m % 2 = 1)
    (rigid : n % 2 = 1 → m = n) : n % 2 = 0 ↔ m + 1 ≤ n := by
  by_cases b : n % 2 = 1
  · have := rigid b
    omega
  · omega

/-- Lengths at (0,0), (x,0), (0,y), (x,y) for signed substitution.
    If the output at the last point is zero, both side points reject. -/
theorem signed {v a b n : Nat} (odd : v % 2 = 1)
    (order : b ≤ v ∧ v ≤ a ∧ b ≤ n ∧ n ≤ a)
    (zero : n % 2 = 1 → a % 2 = 1 ∧ b % 2 = 1)
    (rigidA : a % 2 = 1 → a = v) (rigidB : b % 2 = 1 → b = v) :
    n % 2 = 0 ↔ v+1 ≤ a ∨ b < v := by
  constructor
  · omega
  · intro sep
    by_cases no : n % 2 = 1
    · have aa := rigidA (zero no).1
      have bb := rigidB (zero no).2
      omega
    · omega

/-- With independent subtrees, all completions avoid an odd exposure
    exactly when each exposed child avoids odd lengths throughout its box. -/
theorem children {G X Y : Type} (l r : G → Prop) (oddL : X → Prop) (oddR : Y → Prop)
    (x₀ : X) (y₀ : Y) :
    (∀ g x y, ¬((l g ∧ oddL x) ∨ (r g ∧ oddR y))) ↔
    ((¬∃ g, l g) ∨ (∀ x, ¬oddL x)) ∧ ((¬∃ g, r g) ∨ (∀ y, ¬oddR y)) := by
  constructor
  · intro h
    constructor
    · by_cases e : ∃ g, l g
      · obtain ⟨g,hg⟩ := e
        exact .inr fun x hx => h g x y₀ (.inl ⟨hg,hx⟩)
      · exact .inl e
    · by_cases e : ∃ g, r g
      · obtain ⟨g,hg⟩ := e
        exact .inr fun y hy => h g x₀ y (.inr ⟨hg,hy⟩)
      · exact .inl e
  · rintro ⟨a,b⟩ g x y (⟨hg,hx⟩ | ⟨hg,hy⟩)
    · exact a.elim (fun h => h ⟨g,hg⟩) (fun h => h x hx)
    · exact b.elim (fun h => h ⟨g,hg⟩) (fun h => h y hy)

abbrev Row (α : Type) := Nat → α
def setAt {α : Type} (x : Row α) (i : Nat) (a : α) : Row α :=
  fun j => if j = i then a else x j

variable {α : Type} {k t : Nat} {h : α → Prop}
def hit (h : α → Prop) (k : Nat) (x : Row α) := ∃ i, i < k ∧ h (x i)
def clean (h : α → Prop) (z : α) (x : Row α) (i : Nat) :=
  (∀ j, ¬h (x j)) ∧ ∀ j, i ≤ j → x j = z

/-- On every one-block restriction, if all yes inputs reach the cut,
    a no input must exceed its rank. This is the only hardness premise. -/
def hard (h : α → Prop) (k : Nat) (z : α) (r : Row α → Nat) :=
  ∀ x i, i < k → clean h z x i → ∀ v,
    (∀ a, h a → v ≤ r (setAt x i a)) →
    ∃ a, ¬h a ∧ v < r (setAt x i a)

theorem rowGap {z : α} {r : Row α → Nat} (hz : ¬h z)
    (cheap : hard h k z r)
    (up : ∀ x i a, x i = z → r x ≤ r (setAt x i a))
    {v : Nat} (yes : ∀ x, hit h k x → v ≤ r x) (pos : 0 < k) :
    ∃ x, ¬hit h k x ∧ v+k ≤ r x := by
  have aux : ∀ i, i ≤ k → ∃ x, clean h z x i ∧ (0 < i → v+i ≤ r x) := by
    intro i
    induction i with
    | zero => exact fun _ => ⟨fun _ => z, ⟨fun _ => hz,fun _ _ => rfl⟩,by omega⟩
    | succ i ih =>
      intro le
      obtain ⟨x,c,step⟩ := ih (by omega)
      have hb : ∀ a, h a → v+i ≤ r (setAt x i a) := by
        intro a ha
        have low := yes (setAt x i a) ⟨i,le,by simpa [setAt] using ha⟩
        have mono := up x i a (c.2 i (Nat.le_refl i))
        omega
      obtain ⟨a,no,rise⟩ := cheap x i le c (v+i) hb
      refine ⟨setAt x i a,⟨?_,?_⟩,by omega⟩
      · intro j
        by_cases e : j = i <;> simp [setAt,e,no,c.1]
      · intro j ge
        simp [setAt,show j ≠ i by omega,c.2 j (by omega)]
  obtain ⟨x,c,u⟩ := aux k (Nat.le_refl _)
  exact ⟨x,fun ⟨i,_,hi⟩ => c.1 i hi,u pos⟩

def ready (h : α → Prop) (k : Nat) (top : Row α) (x : Row (Row α)) (i : Nat) :=
  (∀ j, hit h k (x j)) ∧ ∀ j, i ≤ j → x j = top

/-- AND of t ORs of k blocks. Every restriction to an unsettled row
    keeps the same cost bound and the same bottom z for its blocks. -/
theorem andOfOr {z : α} {top : Row α} {r : Row (Row α) → Nat}
    (pos : 0 < k) (hz : ¬h z) (ht : hit h k top)
    (row : ∀ x i, i < t → ready h k top x i → hard h k z (fun a => r (setAt x i a)))
    (up : ∀ x i a j b, a j = z → r (setAt x i a) ≤ r (setAt x i (setAt a j b)))
    (down : ∀ x i a, x i = top → r (setAt x i a) ≤ r x) :
    t*k ≤ r (fun _ => top) := by
  let start : Row (Row α) := fun _ => top
  have path : ∀ i, i ≤ t → ∃ x, ready h k top x i ∧ r x + i*k ≤ r start := by
    intro i
    induction i with
    | zero => exact fun _ => ⟨start,⟨fun _ => ht,fun _ _ => rfl⟩,by simp⟩
    | succ i ih =>
      intro le
      obtain ⟨x,c,step⟩ := ih (by omega)
      have drop : ∃ a, hit h k a ∧ r (setAt x i a) + k ≤ r x := by
        apply Classical.byContradiction
        intro bad
        have lower : ∀ a, hit h k a → r x + 1 - k ≤ r (setAt x i a) := by
          intro a ha
          have : ¬ r (setAt x i a) + k ≤ r x := fun b => bad ⟨a,ha,b⟩
          omega
        obtain ⟨a,_,rise⟩ := rowGap hz (row x i le c) (up x i) lower pos
        have dec := down x i a (c.2 i (Nat.le_refl _))
        omega
      obtain ⟨a,ha,dec⟩ := drop
      refine ⟨setAt x i a,⟨?_,?_⟩,?_⟩
      · intro j
        by_cases e : j = i <;> simp [setAt,e,ha,c.1]
      · intro j ge
        simp [setAt,show j ≠ i by omega,c.2 j (by omega)]
      · rw [Nat.succ_mul]
        omega
  obtain ⟨x,_,stop⟩ := path t (Nat.le_refl _)
  exact Nat.le_trans (Nat.le_add_left _ _) stop

#print axioms evenBox
#print axioms projection
#print axioms signed
#print axioms children
#print axioms rowGap
#print axioms andOfOr

end Rails
