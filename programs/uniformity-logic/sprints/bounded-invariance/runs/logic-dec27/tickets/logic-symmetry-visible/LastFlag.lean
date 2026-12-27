import Std

namespace LastFlag

variable {R : Type}

def untagged (xs : List R) : List (R × Bool) := xs.map (fun x => (x, false))

def total (d : R → Nat) : List R → Nat
  | [] => 0
  | x :: xs => d x + total d xs

theorem pow_add (z : Int) (a b : Nat) : z^(a+b) = z^a * z^b := by
  induction b with
  | zero => simp
  | succ b ih => rw [← Nat.add_assoc, Int.pow_succ, ih, Int.pow_succ, Int.mul_assoc]

variable (d : R → Nat) (F : List (R × Bool) → Int)

/-- F fixes the new vertex. Its argument is the old prefix, with the
    previous maximum tagged. d counts tokens AFTER all new pairs.
    We need only the case of the adjacent law with the tag on the left. -/
def Exchange : Prop :=
  ∀ (l : List R) (x y : R) (r : List R),
    F (untagged l ++ (x,true) :: (y,false) :: untagged r) =
      (-1)^(d x * d y) * F (untagged l ++ (y,false) :: (x,true) :: untagged r)

/-- Transport the tagged occurrence to the end of the old block. -/
theorem move (law : Exchange d F) (l : List R) (x : R) (r : List R) :
    F (untagged l ++ (x,true) :: untagged r) =
      (-1)^(d x * total d r) * F (untagged (l ++ r) ++ [(x,true)]) := by
  induction r generalizing l with
  | nil => simp [total, untagged]
  | cons y ys ih =>
    change F (untagged l ++ (x,true) :: (y,false) :: untagged ys) = _
    rw [law, total, Nat.mul_add, pow_add, Int.mul_assoc]
    have h := ih (l ++ [y])
    simp only [untagged, List.map_append, List.map_cons, List.map_nil,
      List.append_assoc, List.cons_append, List.nil_append] at h ⊢
    rw [h]

/-- Every LABEL is possible, even if its underlying record is repeated. -/
def allPositions (l : List R) : List R → Int
  | [] => 0
  | x :: xs => F (untagged l ++ (x,true) :: untagged xs) +
               allPositions (l ++ [x]) xs

/-- If the untagged word is sorted, these lookups are all canonical. -/
def endLookups (l : List R) : List R → Int
  | [] => 0
  | x :: xs => (-1)^(d x * total d xs) * F (untagged (l ++ xs) ++ [(x,true)]) +
               endLookups (l ++ [x]) xs

theorem forget (law : Exchange d F) (l r : List R) :
    allPositions F l r = endLookups d F l r := by
  induction r generalizing l with
  | nil => rfl
  | cons x xs ih => rw [allPositions, endLookups, move d F law, ih]

/-- Equal records need not yield a positive multiplicity factor.
    Adjacent possible tags on two equal odd records cancel exactly. -/
theorem cancel (law : Exchange d F) (l : List R) (x : R) (r : List R)
    (odd : ∃ k, d x = 2*k+1) :
    F (untagged l ++ (x,true) :: (x,false) :: untagged r) +
    F (untagged l ++ (x,false) :: (x,true) :: untagged r) = 0 := by
  obtain ⟨k,h⟩ := odd
  have neg : (-1 : Int)^(d x * d x) = -1 := by
    have even : ∀ m : Nat, (-1 : Int)^(2*m) = 1 := by
      intro m
      induction m with
      | zero => rfl
      | succ m ih => rw [Nat.mul_succ, pow_add, ih]; rfl
    rw [h, Nat.add_mul, Nat.one_mul, Nat.mul_assoc, pow_add, even, pow_add, even]
    rfl
  rw [law, neg, Int.neg_one_mul]
  omega

#print axioms move
#print axioms forget
#print axioms cancel
end LastFlag
