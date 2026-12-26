import Std

/- A common image bit is added to every rank before summing over samples.
   Every threshold below uses that same image and flag labelling. -/
namespace CommonRankRounding

theorem scoreThreshold (r a : Nat) (f : Nat) (hf : f ≤ 1) :
    a+1 ≤ r+f ↔ a+1 ≤ r ∨ (a ≤ r ∧ f = 1) := by omega

theorem roundedLevel (total h a f : Nat) (hh : 0 < h) (hf : f ≤ 1)
    (hlevel : total / h = a) :
    (a+1)*h ≤ total + h*f ↔ f = 1 := by
  have hlo : a*h ≤ total := (Nat.le_div_iff_mul_le hh).mp (by omega)
  have hhi : total < (a+1)*h := (Nat.div_lt_iff_lt_mul hh).mp (by omega)
  rcases (show f = 0 ∨ f = 1 from by omega) with h | h
  · rw [h, Nat.mul_zero]
    omega
  · rw [h, Nat.mul_one, Nat.add_mul, Nat.one_mul]
    omega

theorem roundedDrop (x y h b : Nat) (hh : 0 < h)
    (hd : x ≤ y + b*h) : x / h ≤ y / h + b := by
  calc
    x / h ≤ (y + b*h) / h := (Nat.le_div_iff_mul_le hh).mpr (Nat.le_trans (Nat.div_mul_le_self x h) hd)
    _ = _ := by rw [Nat.add_mul_div_right _ _ hh]

#print axioms scoreThreshold
#print axioms roundedLevel
#print axioms roundedDrop
end CommonRankRounding
