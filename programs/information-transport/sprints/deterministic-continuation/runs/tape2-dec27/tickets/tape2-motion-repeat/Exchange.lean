import Std

/- The words in a visit consist of the letters actually consumed.
   Locality, compatible held letters and shared boundary states are
   the hypotheses permitting assembly of such visits in the hand proof. -/
namespace RepeatMotion

abbrev Word := List Bool

structure Visit where
  outside : Bool
  ref : Word
  donor : Word

def piece (outSel inSel : Bool) (v : Visit) : Word :=
  if (if v.outside then outSel else inSel) then v.donor else v.ref

def joined (outSel inSel : Bool) (vis : List Visit) : Word :=
  (vis.map (piece outSel inSel)).flatten

def advances (side source : Bool) : List Visit → Nat
  | [] => 0
  | v :: vs =>
    (if v.outside = side then (if source then v.donor else v.ref).length else 0) +
      advances side source vs

theorem lengthParts (o i : Bool) (vis : List Visit) :
    (joined o i vis).length = advances true o vis + advances false i vis := by
  induction vis with
  | nil => simp [joined, advances]
  | cons v vs ih =>
    change (piece o i v ++ joined o i vs).length = _
    rw [List.length_append, ih]
    cases h : v.outside <;> simp [advances, piece, h] <;> omega

/-- The whole exchange preserves length, including a common tail after a stop. -/
theorem stoppedLength (vis : List Visit) (tail : Word)
    (eqOut : advances true true vis = advances true false vis) :
    (joined true false vis ++ tail).length =
      (joined false false vis ++ tail).length := by
  simp only [List.length_append, lengthParts, eqOut]

/-- Match earlier advances in the region we keep.
    The mixed word now starts the donated visit at its donor address. -/
theorem entry (pre : List Visit)
    (eqIn : advances false false pre = advances false true pre) :
    (joined true false pre).length = (joined true true pre).length := by
  simp only [lengthParts, eqIn]

theorem splitWord (o i : Bool) (pre post : List Visit) (v : Visit) :
    joined o i (pre ++ v :: post) =
      joined o i pre ++ (piece o i v ++ joined o i post) := by
  simp [joined]

/-- All bits in the named donor visit arrive at the correct absolute
    positions, for arbitrary other visit lengths and arbitrary tails. -/
theorem wholeVisit (pre post : List Visit) (v : Visit) (tail : Word)
    (outside : v.outside = true)
    (eqIn : advances false false pre = advances false true pre)
    (i : Nat) (hi : i < v.donor.length) :
    (joined true false (pre ++ v :: post) ++ tail)[(joined true true pre).length + i]? =
      v.donor[i]? := by
  rw [splitWord, List.append_assoc,
    List.getElem?_append_right (by rw [entry pre eqIn]; omega),
    entry pre eqIn, Nat.add_sub_cancel_left, List.append_assoc]
  have donated : piece true false v = v.donor := by simp [piece, outside]
  rw [donated, List.getElem?_append_left hi]

/-- A single address in the visit can be any offset of the chosen slab. -/
theorem intact (pre post : List Visit) (v : Visit) (tail bef core aft : Word)
    (outside : v.outside = true)
    (eqIn : advances false false pre = advances false true pre)
    (slab : v.donor = bef ++ (core ++ aft)) (i : Nat) (hi : i < core.length) :
    (joined true false (pre ++ v :: post) ++ tail)[
      (joined true true pre).length + (bef.length + i)]? = core[i]? := by
  rw [wholeVisit pre post v tail outside eqIn _ (by
        rw [slab, List.length_append, List.length_append]; omega),
      slab, List.getElem?_append_right (by omega), Nat.add_sub_cancel_left,
      List.getElem?_append_left hi]

/- Compress eligible old-edge counts in the donated region. -/
def codes (b : Nat) (xs : List Nat) := xs.map (fun x => x / b)

theorem rounded (b : Nat) (hb : 0 < b) (xs : List Nat) :
    b * (codes b xs).sum ≤ xs.sum ∧
      xs.sum ≤ b * (codes b xs).sum + b * xs.length := by
  induction xs with
  | nil => simp [codes]
  | cons x xs ih =>
    have h := Nat.mod_add_div x b
    have hm := Nat.mod_lt x hb
    have step : codes b (x :: xs) = x / b :: codes b xs := rfl
    rw [step, List.sum_cons, List.sum_cons, List.length_cons, Nat.mul_add,
        Nat.mul_add b xs.length, Nat.mul_one]
    omega

/-- The two inequalities bound the unary description and guarantee a
    common payment after loss on at most four strips of length w. -/
theorem receipt (w b T kept : Nat) (xs : List Nat) (hb : 0 < b)
    (budget : kept + xs.sum = T) (strip : xs.length ≤ 4*w)
    (upper : b * (8*w) ≤ T) (lower : T ≤ b * (16*w)) :
    (codes b xs).sum + xs.length ≤ 20*w ∧
    T ≤ 2 * (kept + b * (codes b xs).sum) := by
  obtain ⟨lo, hi⟩ := rounded b hb xs
  have short := Nat.le_of_mul_le_mul_left (Nat.le_trans lo (show xs.sum ≤ b * (16*w) by omega)) hb
  have lengthBound := Nat.mul_le_mul_left b strip
  have split : b * (8*w) = b * (4*w) + b * (4*w) := by
    rw [← Nat.mul_add, show 4*w + 4*w = 8*w by omega]
  omega

theorem sharedPayment (b : Nat) (hb : 0 < b) (xs ys : List Nat)
    (same : codes b xs = codes b ys) :
    b * (codes b xs).sum ≤ xs.sum ∧ b * (codes b xs).sum ≤ ys.sum := by
  exact ⟨(rounded b hb xs).1, by rw [same]; exact (rounded b hb ys).1⟩

theorem individual (b x y : Nat) (same : x / b = y / b) :
    b * (x / b) ≤ min x y := by
  exact Nat.le_min.mpr ⟨Nat.mul_div_le x b, by rw [same]; exact Nat.mul_div_le y b⟩

#print axioms lengthParts
#print axioms stoppedLength
#print axioms entry
#print axioms splitWord
#print axioms wholeVisit
#print axioms intact
#print axioms rounded
#print axioms receipt
#print axioms sharedPayment
#print axioms individual

end RepeatMotion
