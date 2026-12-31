import SlqSpread
import SlqMatching

/- The sharp leading coefficient concerns the regional relaxation only.
   All inequalities below are finite. Fix the reciprocal q first. -/
namespace SlqSharp
open SlqQuery SlqWindow SlqPatch
noncomputable section

def factor (q : ℕ) := 2^8 * (18*q)^5
def threshold (q : ℕ) := max (3*q) ((factor q)^(2*q) + 1)
def charges (u : ℕ) : Set ℕ :=
  {s | ∃ S : Policy u, Windows S ∧ ∀ a, (S a).card ≤ s}
def W (u : ℕ) : ℕ := sInf (charges u)

theorem honestCost (u : ℕ) : T u ∈ charges u := by
  obtain ⟨D,S,cost,hd⟩ := optimalPolicy u
  exact ⟨S,honest hd,cost⟩

theorem least (u : ℕ) : IsLeast (charges u) (W u) :=
  ⟨Nat.sInf_mem ⟨_,honestCost u⟩, fun _ h => Nat.sInf_le h⟩

theorem compare (u : ℕ) : W u ≤ T u := (least u).2 (honestCost u)

variable {q u : ℕ}

theorem slack (hq : 2 ≤ q) (hu : threshold q ≤ u) :
    let l := u/q
    let s := 5*u + 2*l
    let w := 4*u + l
    let H := 3*q*u
    H * (u^4)^u * 2^s * (H*s)^w < (u^3)^w := by
  have size := (le_max_left _ _).trans hu
  have big := (le_max_right _ _).trans hu
  let l := u/q
  let s := 5*u + 2*l
  let w := 4*u + l
  let H := 3*q*u
  have pos : 0 < u := by omega
  have pl : 0 < l := Nat.div_pos (by omega) (by omega)
  have ql : q*l ≤ u := Nat.mul_div_le _ _
  have half : 2*l ≤ u :=
    (Nat.mul_le_mul_right l hq).trans ql
  have under : u ≤ 2*q*l := by
    have mod := Nat.mod_lt u (by omega : 0 < q)
    have e : u%q + q*l = u := Nat.mod_add_div _ _
    have h : q ≤ q*l := Nat.le_mul_of_pos_right _ pl
    rw [mul_assoc]
    omega
  have hs : s ≤ 6*u := by unfold s; omega
  have hw : w ≤ 5*u := by unfold w; omega
  have area : H*s ≤ (18*q)*u^2 := by
    exact (Nat.mul_le_mul_left H hs).trans_eq (by unfold H; ring)
  have count : H ≤ 2^(2*u) := by
    have he : H ≤ u^2 := (Nat.mul_le_mul_right u size).trans_eq (by ring)
    rw [mul_comm 2 u,pow_mul]
    exact he.trans (Nat.pow_le_pow_left Nat.lt_two_pow_self.le 2)
  have pay : (factor q)^u < u^l := by
    have fp : 0 < factor q := by unfold factor; positivity
    have hi := Nat.pow_le_pow_right fp under
    rw [pow_mul] at hi
    exact lt_of_le_of_lt hi (Nat.pow_lt_pow_left (by omega) pl.ne')
  change H * (u^4)^u * 2^s * (H*s)^w < (u^3)^w
  calc
    _ ≤ 2^(2*u) * (u^4)^u * 2^(6*u) * ((18*q)*u^2)^w :=
      Nat.mul_le_mul (Nat.mul_le_mul (Nat.mul_le_mul_right _ count)
        (Nat.pow_le_pow_right (by decide) hs)) (Nat.pow_le_pow_left area w)
    _ = (2^8)^u * (18*q)^w * u^(4*u+2*w) := by
      rw [mul_pow (18*q),pow_add u (4*u) (2*w),pow_mul u 4,pow_mul u 2,
        ← pow_mul 2 8,show 8*u = 2*u+6*u by omega,pow_add 2 (2*u) (6*u)]
      ring
    _ ≤ (2^8)^u * (18*q)^(5*u) * u^(4*u+2*w) :=
      Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by omega) hw))
    _ = (factor q)^u * u^(4*u+2*w) := by rw [factor,mul_pow (2^8) ((18*q)^5),pow_mul (18*q) 5 u]
    _ < u^l * u^(4*u+2*w) := Nat.mul_lt_mul_of_pos_right pay (Nat.pow_pos pos)
    _ = _ := by rw [← pow_add,← pow_mul,show l+(4*u+2*w)=3*w by unfold w; omega]

theorem support (hq : 2 ≤ q) (hu : threshold q ≤ u) :
    ∃ S : Policy u, (∀ a, (S a).card ≤ 5*u+2*(u/q)) ∧ Spread S u (u/q) (3*q*u) := by
  have size := (le_max_left _ _).trans hu
  have pos : 0 < u := by omega
  letI : Nonempty (Index u) := ⟨⟨0,Nat.pow_pos pos⟩⟩
  have hn : 3*q*u ≤ Fintype.card (Request u) := by
    simp only [Request,Fintype.card_fun,Fintype.card_fin]
    calc
      _ ≤ u^2 := (Nat.mul_le_mul_right u size).trans_eq (by ring)
      _ ≤ u^4 := Nat.pow_le_pow_right pos (by decide)
      _ ≤ (u^4)^u := by simpa using Nat.pow_le_pow_right (Nat.pow_pos pos : 0 < u^4) pos
  apply SlqSpread.obtainLists (w := 4*u+u/q) (by positivity) hn (by omega)
  simpa [Request,Index,Fintype.card_fun] using slack hq hu

theorem upper (hq : 2 ≤ q) (hu : threshold q ≤ u) :
    W u ≤ 5*u + 2*(u/q) := by
  obtain ⟨S,price,h⟩ := support hq hu
  have size := (le_max_left _ _).trans hu
  have pl : 0 < u/q := Nat.div_pos (by omega) (by omega)
  have lower : u ≤ 2*q*(u/q) := by
    have m := Nat.mod_lt u (by omega : 0 < q)
    have e := Nat.mod_add_div u q
    have v : q ≤ q*(u/q) := Nat.le_mul_of_pos_right _ pl
    rw [mul_assoc]
    omega
  have room : u^2 + (u/q)*u ≤ (u/q)*(3*q*u) := by
    calc
      _ ≤ (2*q*(u/q))*u + (q*(u/q))*u := Nat.add_le_add
        (by rw [pow_two]; exact Nat.mul_le_mul_right _ lower)
        (Nat.mul_le_mul_right _ (Nat.le_mul_of_pos_left _ (by omega)))
      _ = _ := by ring
  exact (least u).2 ⟨S,SlqMatching.regional (by omega) h pl room,price⟩

theorem sharp (ε : ℝ) (he : 0 < ε) :
    ∃ U : ℕ, ∀ u ≥ U, (5-ε)*(u : ℝ) ≤ W u ∧ (W u : ℝ) ≤ (5+ε)*u := by
  obtain ⟨V,hV⟩ := SlqWindow.asymptotic ε he
  obtain ⟨k,hk⟩ := exists_nat_gt (2 / ε)
  let q := k+2
  refine ⟨max V (threshold q),fun u hu => ?_⟩
  obtain ⟨S,good,budget⟩ := (least u).1
  refine ⟨hV u (by omega) S _ good budget,?_⟩
  have pay := upper (show 2 ≤ q by unfold q; omega) (show threshold q ≤ u by omega)
  have pay' : (W u : ℝ) ≤ 5*u + 2*(↑(u/q) : ℝ) := by exact_mod_cast pay
  have large : 2 ≤ (q : ℝ) * ε :=
    (div_le_iff₀ he).mp (hk.le.trans (Nat.cast_le.mpr (Nat.le_add_right k 2)))
  have ql : (q : ℝ)*↑(u/q) ≤ u := by exact_mod_cast Nat.mul_div_le u q
  have charge := (mul_le_mul_of_nonneg_right large (Nat.cast_nonneg (α := ℝ) (u/q))).trans
    (show (q : ℝ)*ε*↑(u/q) ≤ (u : ℝ)*ε by
      rw [mul_right_comm]
      exact mul_le_mul_of_nonneg_right ql he.le)
  linarith

#print axioms least
#print axioms compare
#print axioms slack
#print axioms support
#print axioms upper
#print axioms sharp
end
end SlqSharp
