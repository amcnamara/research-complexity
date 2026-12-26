import OneBlock

/- For a random circuit law, fix one empirical list on all inputs.
   These lemmas concern only the resulting integers and score cuts.
   No assumptions on the cost of forming those cuts are formalized. -/
namespace DropBudget
open OneBlock

/-- At a fixed cell the threshold on the sum of the odd cuts recovers
    the label. The two outer comparisons turn it into the global cut. -/
theorem roundedCut {a v w l j : Nat} (label : Bool)
    (gap : if label then l + w ≤ v else v ≤ l) (pos : 0 < w) :
    (2*j+1 ≤ 2*(a/w) + label.toNat) ↔
      ((j+1)*w ≤ a ∨ (j*w ≤ a ∧ (j+1)*w+l ≤ a+v)) := by
  have lo : j ≤ a/w ↔ j*w ≤ a := Nat.le_div_iff_mul_le pos
  have hi : j+1 ≤ a/w ↔ (j+1)*w ≤ a := Nat.le_div_iff_mul_le pos
  have identity : (j+1)*w = j*w+w := Nat.succ_mul j w
  cases label <;> simp at gap ⊢ <;> omega

/-- Aggregate rank A is at most the sample count times the per-draw
    number of available falls. The gap need only exceed this total
    divided by the number of blocks. -/
theorem packed {W : Type} (good : W → Prop) (top : W) (valid : good top)
    (b w l : Nat) (rank votes : (Nat → W) → Nat)
    (cap : rank (fun _ => top) < b * w)
    (down : ∀ c i x, c i = top → rank (put c i x) ≤ rank c)
    (yes : ∀ c, (∀ j, j < b → good (c j)) → l + w ≤ votes c)
    (no : ∀ c j, j < b → ¬ good (c j) → votes c ≤ l) :
    ∃ i c, i < b ∧ ready good top b (i+1) c ∧ ∀ x,
      good x ↔ rank c + l < rank (put c i x) + votes (put c i x) := by
  obtain ⟨i, c, hi, hc, test⟩ := extract good top valid b w rank
    (fun x => 2 * votes x + 5 * w - 2 * l) cap down
    (fun x hx => by have := yes x hx; dsimp; omega)
    (fun x j hj hbad => by have := no x j hj hbad; dsimp; omega)
  refine ⟨i, c, hi, hc, fun x => ?_⟩
  have below := down c i x (hc.2 i (Nat.lt_succ_self _))
  rw [test x]
  omega

/-- One positive comparison per block suffices at each odd cut of
    the AND. The nonempty hypothesis is used when the total is low. -/
theorem joint {b : Nat} (pos : 0 < b) (bits : Fin b → Bool)
    (s j : Nat) :
    (j < s ∨ (j = s ∧ ∀ i, bits i = true)) ↔
      ∀ i, j+1 ≤ s + (bits i).toNat := by
  constructor
  · rintro (hlt | ⟨heq, all⟩) i
    · omega
    · rw [all i]; simp [heq]
  · intro h
    have first := h ⟨0,pos⟩
    have bound : j ≤ s := by
      cases h0 : bits ⟨0,pos⟩ <;> rw [h0] at first <;> simp at first <;> omega
    by_cases lower : j < s
    · exact Or.inl lower
    refine Or.inr ⟨by omega, ?_⟩
    intro i
    have bit := h i
    cases eq : bits i
    · rw [eq] at bit; simp at bit; omega
    · rfl

/-- Here u = 2^k. Count ordinary transitions at exact success and
    transitions with advantage one third for the randomized comparison. -/
theorem adjacent (u : Nat) (pos : 1 ≤ u) :
    (2*u-1) / u = 1 ∧
    (3*(2*u-1)) / (3*(u-1)+1) = (if u = 1 then 3 else 2) ∧
    (2*u-1 ≤ 3*(u-1) ↔ 2 ≤ u) := by
  have div (a b t : Nat) (bp : 0 < b) (lo : t*b ≤ a) (hi : a < (t+1)*b) :
      a/b = t := by
    have low := (Nat.le_div_iff_mul_le bp).mpr lo
    have high := (Nat.div_lt_iff_lt_mul bp).mpr hi
    omega
  refine ⟨div _ _ 1 pos (by omega) (by omega), ?_, by omega⟩
  split
  · subst u; decide
  · exact div _ _ 2 (by omega) (by omega) (by omega)

#print axioms roundedCut
#print axioms packed
#print axioms joint
#print axioms adjacent
end DropBudget
