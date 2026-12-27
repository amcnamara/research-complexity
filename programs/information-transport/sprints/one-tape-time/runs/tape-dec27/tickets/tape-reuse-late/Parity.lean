import Std

/-! Bound a pair of projected pattern sets. No linear-algebra library.
    Coordinates above the stated dimension are ignored. -/

namespace ShiftParity

abbrev Word := Nat → Bool

def dot : Nat → Word → Word → Bool
  | 0, _, _ => false
  | n+1, x, y => dot n x y ^^ (x n && y n)

def mixed : Nat → Word → Word → Word → Word → Bool
  | 0, _, _, _, _ => false
  | n+1, x, a, y, b => mixed n x a y b ^^ ((x n ^^ a n) && (y n ^^ b n))

private theorem bit_identity :
    ∀ p q r s x a y b : Bool,
    (((p ^^ q) ^^ (r ^^ s)) ^^ ((x ^^ a) && (y ^^ b))) =
    (((p ^^ (x && y)) ^^ (q ^^ (a && y))) ^^
      ((r ^^ (x && b)) ^^ (s ^^ (a && b)))) := by decide

theorem four (n : Nat) (x a y b : Word) :
    mixed n x a y b =
      ((dot n x y ^^ dot n a y) ^^ (dot n x b ^^ dot n a b)) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [mixed, dot, ih]
    exact bit_identity _ _ _ _ _ _ _ _

def Separated (n : Nat) (X : List Word) : Prop :=
  ∀ x ∈ X, ∀ a ∈ X, (∀ i, i < n → x i = a i) → x = a

def Orth (n : Nat) (X Y : List Word) : Prop :=
  ∀ x ∈ X, ∀ a ∈ X, ∀ y ∈ Y, ∀ b ∈ Y, mixed n x a y b = false

theorem symmetry {n : Nat} {X Y : List Word} (h : Orth n X Y) : Orth n Y X := by
  intro y hy b hb x hx a ha
  have sym (i : Nat) : mixed i y b x a = mixed i x a y b := by
    induction i with
    | zero => rfl
    | succ i ih => simp only [mixed, ih, Bool.and_comm]
  rw [sym]
  exact h x hx a ha y hy b hb

private theorem same_prefix {x a y b : Word} (n : Nat)
    (e : ∀ i, i < n → y i = b i) : mixed n x a y b = false := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [mixed, ih (fun i hi => e i (by omega)), e n (by omega)]
    simp

private theorem keep {n : Nat} {X : List Word} (h : Separated (n+1) X)
    {x a : Word} (hx : x ∈ X) (ha : a ∈ X)
    (e : ∀ i, i < n → x i = a i) (last : x n = a n) : x = a := by
  apply h x hx a ha
  intro i hi
  rcases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hi) with p | p
  · exact e i p
  · rw [p, last]

/-- If both lists had collisions after deleting their last coordinate,
    a pair of differences would intersect in precisely that coordinate. -/
theorem shorter {n : Nat} {X Y : List Word} (sx : Separated (n+1) X)
    (sy : Separated (n+1) Y) (h : Orth (n+1) X Y) :
    Separated n X ∨ Separated n Y := by
  classical
  by_cases left : Separated n X
  · exact Or.inl left
  right
  intro y hy b hb e
  apply keep sy hy hb e
  by_cases last : y n = b n
  · exact last
  exfalso
  apply left
  intro x hx a ha f
  apply keep sx hx ha f
  have eq := h x hx a ha y hy b hb
  rw [mixed, same_prefix n e] at eq
  cases Xn : x n <;> cases An : a n <;> cases Yn : y n <;> cases Bn : b n <;>
    simp [Xn, An, Yn, Bn] at last eq ⊢

def part (n : Nat) (c : Bool) (X : List Word) :=
  X.filter (fun w => w n == c)

theorem in_part {n : Nat} {c : Bool} {x : Word} {X : List Word} :
    x ∈ part n c X ↔ x ∈ X ∧ x n = c := by simp [part]

theorem partition (n : Nat) (X : List Word) :
    (part n false X).length + (part n true X).length = X.length := by
  unfold part
  induction X with
  | nil => rfl
  | cons x xs ih =>
    cases e : x n <;> simp [List.filter_cons, e] at * <;> omega

private theorem zero_length {X : List Word} (nd : X.Nodup) (sep : Separated 0 X) :
    X.length ≤ 1 := by
  match X with
  | [] => exact Nat.zero_le _
  | [_] => exact Nat.le_refl _
  | x :: a :: xs =>
    have e := sep x (by simp) a (by simp) (by intro i hi; omega)
    exact False.elim ((List.nodup_cons.mp nd).1 (by simp [e]))

def Bound (n : Nat) : Prop :=
  ∀ X Y : List Word, X.Nodup → Y.Nodup →
    Separated n X → Separated n Y → Orth n X Y → X.length * Y.length ≤ 2^n

private theorem cut {n : Nat} (ih : Bound n) {X Y : List Word}
    (nx : X.Nodup) (ny : Y.Nodup) (sx : Separated n X) (sy : Separated (n+1) Y)
    (h : Orth (n+1) X Y) : X.length * Y.length ≤ 2^(n+1) := by
  have half (c : Bool) : X.length * (part n c Y).length ≤ 2^n := by
    apply ih X _ nx (List.Nodup.sublist List.filter_sublist ny) sx
    · intro y hy b hb e
      have u := in_part.mp hy
      have v := in_part.mp hb
      exact keep sy u.1 v.1 e (u.2.trans v.2.symm)
    · intro x hx a ha y hy b hb
      have u := in_part.mp hy
      have v := in_part.mp hb
      have eq := h x hx a ha y u.1 b v.1
      rw [mixed, u.2, v.2] at eq
      simpa using eq
  rw [← partition n Y, Nat.mul_add, Nat.pow_succ, Nat.mul_two]
  exact Nat.add_le_add (half false) (half true)

/-- Delete one coordinate from both projections, splitting only one of them. -/
theorem orth_bound (n : Nat) : Bound n := by
  induction n with
  | zero =>
    intro X Y nx ny sx sy _
    exact Nat.mul_le_mul (zero_length nx sx) (zero_length ny sy)
  | succ n ih =>
    intro X Y nx ny sx sy h
    rcases shorter sx sy h with left | right
    · exact cut ih nx ny left sy h
    · rw [Nat.mul_comm]
      exact cut ih ny nx right sx (symmetry h)

/-- The four-corner cancellation condition applies even when each side
    contributes an arbitrary additional term depending only on that side. -/
theorem rectangle {n : Nat} {X Y : List Word}
    (nx : X.Nodup) (ny : Y.Nodup)
    (sx : Separated n X) (sy : Separated n Y)
    (row col : Word → Bool) (bit : Bool)
    (answer : ∀ x ∈ X, ∀ y ∈ Y, (dot n x y ^^ row x ^^ col y) = bit) :
    X.length * Y.length ≤ 2^n := by
  apply orth_bound n X Y nx ny sx sy
  intro x hx a ha y hy b hb
  have solve (u : Word) (hu : u ∈ X) (v : Word) (hv : v ∈ Y) :
      dot n u v = (bit ^^ row u ^^ col v) := by
    rw [← answer u hu v hv]
    cases dot n u v <;> cases row u <;> cases col v <;> rfl
  rw [four, solve x hx y hy, solve a ha y hy, solve x hx b hb, solve a ha b hb]
  cases bit <;> cases row x <;> cases row a <;> cases col y <;> cases col b <;> rfl

#print axioms shorter
#print axioms orth_bound
#print axioms rectangle

end ShiftParity
