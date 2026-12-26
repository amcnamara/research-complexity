import Std

/- Every coordinate has a positive zero wire and a positive one wire.
   A missing pair may be filled arbitrarily for the comparison.
   No hypothesis asserts that a port is called on the intermediate words. -/
namespace Variation

variable {I : Type}
abbrev Word (I : Type) := I → Bool
abbrev Port (I : Type) := I → Bool → Bool

def up (x y : Port I) : Prop := ∀ i b, x i b = true → y i b = true

def hole (x : Port I) (i : I) : Bool := !(x i false || x i true)

def both (x : Port I) (i : I) : Bool := x i false && x i true

def fills (x : Port I) (w : Word I) : Prop :=
  ∀ i, hole x i = false → x i (w i) = true

def count (is : List I) (p : I → Bool) : Nat := (is.filter p).length

def dist (is : List I) (w v : Word I) : Nat := count is (fun i => w i != v i)

theorem changed (x y z : Port I) (w v : Word I) (hw : fills x w) (hv : fills y v)
    (hx : up x z) (hy : up y z) (i : I) (hne : w i ≠ v i) :
    hole x i = true ∨ hole y i = true ∨ both z i = true := by
  cases h : hole x i with
  | true => exact .inl rfl
  | false =>
    cases k : hole y i with
    | true => exact .inr (.inl rfl)
    | false =>
      have a := hx i (w i) (hw i h)
      have b := hy i (v i) (hv i k)
      right
      right
      cases hw' : w i <;> cases hv' : v i <;> simp_all [both]

theorem localCost (is : List I) (x y z : Port I) (w v : Word I)
    (hw : fills x w) (hv : fills y v) (hx : up x z) (hy : up y z) :
    dist is w v ≤ count is (hole x) + count is (hole y) + count is (both z) := by
  induction is with
  | nil => simp [dist, count]
  | cons i is ih =>
    have h := changed x y z w v hw hv hx hy i
    unfold dist count at *
    simp only [List.filter_cons]
    by_cases hne : w i = v i
    · simp only [hne, bne_self_eq_false, Bool.false_eq_true, ↓reduceIte]
      split <;> split <;> split <;> simp_all only [List.length_cons, or_false, false_or] <;> omega
    · specialize h hne
      have hb : (w i != v i) = true := by simp [hne]
      rcases h with h | h | h <;>
        simp only [hb, h, ↓reduceIte, List.length_cons] <;>
        split <;> split <;> (try simp only [List.length_cons]) <;> omega

theorem triangle (is : List I) (w v t : Word I) :
    dist is w t ≤ dist is w v + dist is v t := by
  induction is with
  | nil => simp [dist, count]
  | cons i is ih =>
    unfold dist count at *
    cases h : w i <;> cases k : v i <;> cases j : t i <;>
      simp [List.filter_cons, h, k, j] <;> omega

theorem radius (is : List I) (x z : Nat → Port I) (w : Nat → Word I)
    (b r : Nat) (valid : ∀ j, fills (x j) (w j))
    (holes : ∀ j, count is (hole (x j)) ≤ b)
    (conflict : ∀ j, count is (both (z j)) ≤ r)
    (above : ∀ j, up (x j) (z j) ∧ up (x (j+1)) (z j))
    (n : Nat) : dist is (w 0) (w n) ≤ n * (b+b+r) := by
  induction n with
  | zero =>
    have h : ∀ l : List I, dist l (w 0) (w 0) = 0 := by
      intro l
      induction l with
      | nil => rfl
      | cons i l ih => simp [dist, count, List.filter_cons]
    simp [h]
  | succ n ih =>
    have step := localCost is _ _ _ _ _ (valid n) (valid (n+1)) (above n).1 (above n).2
    apply Nat.le_trans (triangle is (w 0) (w n) (w (n+1)))
    rw [Nat.succ_mul]
    have := conflict n
    have h := holes n
    have k := holes (n+1)
    omega

#print axioms changed
#print axioms localCost
#print axioms triangle
#print axioms radius
end Variation
