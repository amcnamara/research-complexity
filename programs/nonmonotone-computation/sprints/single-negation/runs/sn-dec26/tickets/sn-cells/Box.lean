import Std

/- The two-sided certificate argument on the parameter cube of pairs.md.
   A protected one can be retained in a smaller word. A protected zero
   can be retained in a larger word. -/
namespace PairBox

abbrev Word (I : Type) := I → Prop
variable {I A B : Type}

def le (x y : Word I) := ∀ i, x i → y i
def avoid (x z : Word I) := ∀ i, x i → ¬ z i

/-- The order of selection matters. First take a column at the top,
    then a row at the set of protected ones for that column. -/
theorem box (smallOne smallZero : Word I → Prop)
    (g : Word I → Prop) (P : A → Word I → Prop) (Q : B → Word I → Prop)
    (large : g (fun _ => True)) (few : ∀ w, smallOne w → ¬g w)
    (rows : ∀ x, ¬g x → ∃ i z, smallZero z ∧ avoid x z ∧
      ∀ a, le x a → avoid a z → P i a)
    (cols : ∀ y, g y → ∃ j w, smallOne w ∧ le w y ∧
      ∀ a, le a y → le w a → ¬Q j a) :
    ∃ i j w z, smallOne w ∧ smallZero z ∧ avoid w z ∧
       ∀ a, le w a → avoid a z → P i a ∧ ¬ Q j a := by
  obtain ⟨j,w,sw,_,off⟩ := cols _ large
  obtain ⟨i,z,sz,d,on⟩ := rows _ (few w sw)
  exact ⟨i,j,w,z,sw,sz,d,fun a lower upper =>
    ⟨on a lower upper,off a (fun _ _ => trivial) lower⟩⟩

/-- If fewer than two enabled rows have two unprotected positions, then
    one of the three size alternatives must hold. -/
theorem count (m b p q disabled narrow wide : Nat) (all : m = disabled+narrow+wide)
    (paid : disabled ≤ p) (thin : narrow * (b-1) ≤ q)
    (width : 2 ≤ b) (tooFew : wide < 2) :
    m ≤ p+1 ∨ b ≤ q ∨ (m ≤ p+2 ∧ b ≤ q+1) := by
  by_cases n0 : narrow = 0
  · omega
  have atLeast := Nat.mul_le_mul_right (b-1) (show 1 ≤ narrow by omega)
  by_cases n1 : narrow = 1
  · omega
  have twice := Nat.mul_le_mul_right (b-1) (show 2 ≤ narrow by omega)
  omega

/-- The two equal sums are incompatible with strict rejection of both
    mixed patterns. Coefficients may have either sign. -/
theorem trade (a b c d t : Int)
    (on : t ≤ a+b) (alsoOn : t ≤ c+d) (off : a+c < t) (alsoOff : b+d < t) :
    False := by omega

/-- The nonconstant threshold in the mixed upper construction. -/
theorem mixed (b hits : Nat) (last : Bool)
    (bound : hits ≤ b) :
    b ≤ (if last then b else 0) + hits ↔ last = true ∨ hits = b := by
  cases last <;> simp <;> omega

#print axioms box
#print axioms count
#print axioms trade
#print axioms mixed
end PairBox
