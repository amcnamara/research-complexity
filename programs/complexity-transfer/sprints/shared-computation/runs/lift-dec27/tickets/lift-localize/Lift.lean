import Graph

/-! From two external inputs and explicit rational inequalities to a
lower bound on the number of distinct rectangle vertices. -/
namespace Localize
open Finset

variable {I M O : Type} [Fintype I] [Fintype M] [DecidableEq I] [DecidableEq M] [Nonempty M]
variable {S : Word I → O → Prop} {t D : ℕ} {r h δ : ℚ} (G : Graph M S D)

theorem sweep (cost : Costs M t r h δ) (range : FullRange I M r h)
    (law : Moment (Cylinder (I := I) (M := M) t) t) (b : ℕ) (hD : b ≤ D) :
    ∃ X Y, 1 ≤ mass X + b*δ ∧ 1 ≤ mass Y + b*δ ∧ Ready G b t X Y := by
  induction b with
  | zero =>
    refine ⟨univ,univ,?_,?_,?_⟩
    · simp [one]
    · simp [one]
    · intro v hv
      omega
  | succ b ih =>
    obtain ⟨X,Y,x,y,old⟩ := ih (by omega)
    obtain ⟨E,F,e,f,new⟩ := process G ⟨b,hD⟩ old cost range law
    refine ⟨X \ E,Y \ F,?_,?_,new⟩
    · push_cast
      linarith [subadd X E]
    · push_cast
      linarith [subadd Y F]

include G

theorem simulate (cost : Costs M t r h δ) (range : FullRange I M r h)
    (law : Moment (Cylinder (I := I) (M := M) t) t)
    (budget : (D : ℚ)*δ ≤ 1/4) (a : Word I) : Fits S t ∅ a := by
  obtain ⟨X,Y,x,y,live⟩ := sweep G cost range law D le_rfl
  have start : Good S t X Y := (live G.root G.root.isLt).shrink
    (fun u hu => mem_inter.mpr ⟨hu,G.fullRows u⟩) (fun v hv => mem_inter.mpr ⟨hv,G.fullCols v⟩)
  have step : Next S t X Y :=
    .inr ⟨X,Subset.rfl,Y,Subset.rfl,by linarith,by linarith,start⟩
  have sp : Spread (univ : Finset (Row I M)) ∅ (Fintype.card M : ℚ) := by
    intro K _ b
    rw [one]
    exact capacity _ K b
  have heavy : mass (univ : Finset (Row I M)) ≤ 2 * mass X := by rw [one]; linarith
  have lower : (1 : ℚ) ≤ D := by
    have := G.root.isLt
    exact_mod_cast (show 1 ≤ D by omega)
  have bound : h ≤ 1/4 := by
    have h8 := mul_le_mul_of_nonneg_right (one_le_pow₀ (by norm_num : (1 : ℚ) ≤ 8) (n := t))
      cost.minCell.le
    linarith [cost.columns, mul_le_mul_of_nonneg_right lower cost.nonneg]
  have h3 : h^3 ≤ h := pow_le_of_le_one cost.minCell.le (by linarith) (by decide)
  refine state range cost.spread (by linarith : 0 < mass X)
    (by linarith : h^3 ≤ mass Y)
    (by simp [Fixed]) (thin sp (subset_univ X) heavy cost.spread cost.room)
    (by simpa using cost.pos) (by simp [Agree]) step

def delta (d : ℕ) : ℚ := 1 / (4 * 2^d)
def cutoff (d t : ℕ) : ℚ := delta d / 8^t

/-- Rational threshold form of (1), before substituting logarithms.
The source obstruction is the absence of a subcube derivation at width < t. -/
theorem lift {d : ℕ} (hard : ¬ Fits S t ∅ (fun _ => false)) (pos : 0 < t)
    (hr : 0 ≤ r) (room : 2*r ≤ Fintype.card M)
    (price : 4 * 2^d * r^t ≤ (Fintype.card M : ℚ)^t)
    (range : FullRange I M r (cutoff d t))
    (law : Moment (Cylinder (I := I) (M := M) t) t) : 2^d < D := by
  have hδ : 0 < delta d := div_pos (by norm_num) (by positivity)
  have hc : 0 < cutoff d t := div_pos hδ (by positivity)
  have cost : Costs M t r (cutoff d t) (delta d) := by
    refine ⟨pos,hr,room,hc,hδ.le,?_,?_⟩
    · unfold cutoff
      exact le_of_eq (mul_div_cancel₀ _ (by positivity))
    · unfold delta
      rw [one_div, le_inv_mul_iff₀ (by positivity)]
      exact price
  apply lt_of_not_ge
  intro hn
  have size : (D : ℚ) ≤ 2^d := by exact_mod_cast hn
  apply hard
  apply simulate G cost range law
  unfold delta
  rw [← mul_div_assoc, mul_one, div_le_iff₀ (by positivity)]
  linarith

#print axioms sweep
#print axioms simulate
#print axioms lift
end Localize
