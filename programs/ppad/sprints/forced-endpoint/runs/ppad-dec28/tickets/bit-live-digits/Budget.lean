import Std

namespace LiveBudget

-- Condition on all other colours. For each field the bits on which it
-- owns no occurrence predict arbitrary functions of the owned targets.
-- Recording discrepancies there and retaining the owned targets is a
-- permutation of the entire cube, even with repetitions in that field.
def encode {I : Type} (own : I → Bool) (predict : (I → Bool) → I → Bool)
    (x : I → Bool) (i : I) : Bool :=
  if own i then x i else x i ^^ predict x i

theorem errors {I : Type} (own : I → Bool) (predict : (I → Bool) → I → Bool)
    (depends : ∀ x y, (∀ i, own i = true → x i = y i) → predict x = predict y)
    (x : I → Bool) :
    encode own predict (encode own predict x) = x := by
  have same : predict (encode own predict x) = predict x :=
    depends _ _ (by intro i h; simp [encode, h])
  funext i
  simp only [encode]
  rw [same]
  cases own i <;> cases x i <;> cases predict x i <;> rfl

-- All variables are counts of bit positions. M is old width times
-- new name width, d counts distinct private candidates in high fields,
-- h bounds their capacity, p is private, q remains after discarding
-- fields with less than one percent private positions.
theorem private_budget {M d h p q : Nat}
    (many : 399999*M ≤ 100000*d) (few : 100000*h ≤ 402001*M)
    (charged : 2*d ≤ h+p) (drop : 99*(p-q)+p ≤ h) :
    39795*M ≤ 10000*q := by omega

-- Bad records are charged to one of their two names with > w/5 losses.
theorem old_records {m w q bad : Nat} (hw : 0 < w)
    (kept : 39795*(m*w) ≤ 10000*q)
    (loss : bad*w+5*q ≤ 20*(m*w)) :
    10000*bad ≤ 1025*m := by
  apply Nat.le_of_mul_le_mul_right _ hw
  rw [Nat.mul_assoc, Nat.mul_assoc]
  omega

-- Q kept fields outside the list of fixed names, R potential read
-- indices, V kept fields whose output index is in R.
theorem visible_budget {m n w q Q R V extra : Nat} (hw : 0 < w)
    (narrow : 100*n ≤ 251*m)
    (kept : 39795*(m*w) ≤ 10000*q) (capacity : q ≤ Q*w)
    (rare : 10000*extra ≤ m)
    (small : R + Q ≤ 2*n+extra)
    (second : V+m ≤ 2*R+extra) :
    1000*V ≤ 1082*m := by
  have count : 39795*m ≤ 10000*Q := by
    apply Nat.le_of_mul_le_mul_right _ hw
    rw [Nat.mul_assoc, Nat.mul_assoc]
    exact Nat.le_trans kept (Nat.mul_le_mul_left _ capacity)
  omega

-- A field need only have one percent private bits. If two different
-- slots each left fewer than w/100000 outside, they would overlap.
theorem one_dominant {w p a b : Nat} (width : w ≤ 100*p)
    (one : 100000*(p-a) < w) (two : 100000*(p-b) < w) (dis : a+b ≤ p) :
    False := by omega

-- At most 101 fields per slot. Even two such lists leave two private
-- hidden digits available in an eligible offset with < .79w visible.
theorem available {w hidden p visible frozen : Nat} (large : 3000 ≤ w)
    (good : 799*w ≤ 1000*p)
    (outside : 100*visible < 79*w)
    (cost : 100000*frozen ≤ 202*w)
    (left : p ≤ hidden+visible+frozen) :
    2 ≤ hidden := by omega

-- Multiply numbers of vertices or slots by the common expected
-- degree. D and the actual edge counts can be scaled to integers.
theorem surviving_pairs {M pairs bad V ports offsets removed : Nat}
    (many : 1995*M ≤ 1000*pairs)
    (discard : 1000*bad ≤ 103*M)
    (core : 1000*V ≤ 1082*M)
    (p : ports ≤ V) (h : 79*offsets ≤ 100*V)
    (count : 2000*removed ≤ 1001*(4*bad+2*ports+offsets)) :
    20*M + 1000*removed ≤ 1000*pairs := by omega

-- Either extreme completion leaves a margin against later toggles.
theorem tails {w base free a b r : Nat}
    (large : 4*r ≤ free)
    (low : a ≤ base+r)
    (high : base+free ≤ b+r) :
    4*a+free ≤ 2*w ∨ 2*w+free ≤ 4*b := by omega

#print axioms errors
#print axioms private_budget
#print axioms old_records
#print axioms visible_budget
#print axioms one_dominant
#print axioms available
#print axioms surviving_pairs
#print axioms tails
end LiveBudget
