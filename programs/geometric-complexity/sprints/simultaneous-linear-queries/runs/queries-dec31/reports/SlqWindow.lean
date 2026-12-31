import SlqLinear

/- Allow a fresh dictionary for every small sample. All requests that
   miss fewer than u labels must still use their prescribed lists.
   The other requests can even use the entire new dictionary.
   The counting argument specializes SlqSample and SlqLinear to this
   weaker quantifier. No global dictionary is assumed. -/
namespace SlqWindow
open Finset SlqQuery SlqSample SlqCapture SlqLinear
noncomputable section
open scoped Classical

variable {u q s : ℕ}

def Windows (S : Policy u) : Prop :=
  ∀ X : Finset (Index u), X.card ≤ u^2 →
    ∃ (D : Store u) (P : Policy u), spans D P ∧
      ∀ a, (S a \ X).card < u → P a = S a

theorem honest {S : Policy u} {D : Store u} (h : recovers D S) : Windows S :=
  fun _ _ => ⟨D,S,(model D S).mp h,fun _ _ => rfl⟩

theorem countLocal (hu : 0 < u) {S : Policy u} (ok : Windows S)
    {j w b : ℕ} (hj : 0 < j) (ju : j ≤ u) (bw : b ≤ w) (width : w ≤ u^2)
    (budget : ∀ a, (S a).card ≤ b + (u-j)) :
    (u^4)^u * (u^3 - b).choose (w-b) ≤ (u^3).choose w * (u^4)^(w/j) := by
  let A := (univ : Finset (Request u))
  let B := (univ : Finset (Index u)).powersetCard w
  let hit (a : Request u) (X : Finset (Index u)) := (S a \ X).card ≤ u-j
  have ac : A.card = (u^4)^u := by simp [A,Request,Fintype.card_fun]
  have bc : B.card = (u^3).choose w := by simp [B,Index,card_powersetCard]
  rw [← ac, ← bc]
  apply doubleCount A B hit
  · intro a _
    have room : w ≤ u^3 := width.trans (Nat.pow_le_pow_right hu (by decide))
    have hr : w ≤ Fintype.card (Index u) := by simpa [Index] using room
    have h := many (S a) bw hr (budget a)
    rw [show Fintype.card (Index u) = u^3 by simp [Index]] at h
    exact h
  · intro X hx
    have wx := (mem_powersetCard.mp hx).2
    obtain ⟨D,P,hd,same⟩ := ok X (wx.le.trans width)
    rw [← wx]
    refine captured hu D P hd X hj ju _ ?_
    intro a ha
    have miss : (S a \ X).card ≤ u-j := (mem_filter.mp ha).2
    rw [same a (by omega)]
    exact miss

theorem bound (hu : 0 < u) {S : Policy u} (ok : Windows S) {j w b h : ℕ}
    (hj : 0 < j) (ju : j ≤ u) (bw : b ≤ w) (room : w ≤ u^3)
    (width : w ≤ u^2) (budget : ∀ a, (S a).card ≤ b + (u-j)) (cond : u^3 ≤ h * (w-b)) :
    (u^4)^u ≤ (u^4)^(w/j) * h^b := by
  have main := countLocal hu ok hj ju bw width budget
  have pos : 0 < (u^3-b).choose (w-b) * w.choose b :=
    Nat.mul_pos (Nat.choose_pos (by omega)) (Nat.choose_pos bw)
  apply Nat.le_of_mul_le_mul_right _ pos
  calc
    _ = ((u^4)^u * (u^3-b).choose (w-b)) * w.choose b := by ring
    _ ≤ ((u^3).choose w * (u^4)^(w/j)) * w.choose b := Nat.mul_le_mul_right _ main
    _ = (u^4)^(w/j) * ((u^3).choose w * w.choose b) := by ring
    _ = (u^4)^(w/j) * ((u^3).choose b * (u^3-b).choose (w-b)) := by rw [Nat.choose_mul room bw]
    _ ≤ (u^4)^(w/j) * ((h^b * w.choose b) * (u^3-b).choose (w-b)) :=
      Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _ (ratio cond))
    _ = _ := by ring

theorem lower {S : Policy u} (ok : Windows S) (budget : ∀ a, (S a).card ≤ s)
    (hq : 2 ≤ q) (big : 48*q^2 ≤ u) (size : (8*q^2)^q ≤ u) :
    5*(q*u) ≤ q*s + 11*u := by
  by_cases high : 6*u ≤ s
  · nlinarith [Nat.mul_le_mul_left q high]
  let j := u / q
  let b := s - (u-j)
  have hb : b ≤ 6*u := by unfold b; omega
  have hu : 1 < u := by nlinarith
  obtain ⟨hj,ju,bw,room,cond⟩ := parameters hq big hb
  have pay : s ≤ b + (u-j) := by unfold b; omega
  have price := bound (by omega) ok hj ju bw room (Nat.pow_le_pow_left ju 2)
    (fun a => (budget a).trans pay) cond
  have div : j^2 / j = j := by rw [pow_two,Nat.mul_div_cancel _ hj]
  change (u^4)^u ≤ (u^4)^(j^2/j) * (8*q^2*u)^b at price
  rw [div] at price
  have exp := exponent hu size price
  have jq : q*j ≤ u := Nat.mul_div_le _ _
  have qu : 2*u ≤ q*u := Nat.mul_le_mul_right _ hq
  have bp : 0 < b := by
    by_contra! h
    rw [show b = 0 by omega,mul_zero] at exp
    omega
  have beq : b + u = s + j := by unfold b at *; omega
  have eq := congrArg (fun t => q*t) beq
  simp only [mul_add] at eq
  omega

theorem asymptotic (ε : ℝ) (he : 0 < ε) :
    ∃ U : ℕ, ∀ u ≥ U, ∀ (S : Policy u) (s : ℕ), Windows S →
      (∀ a, (S a).card ≤ s) → (5 - ε) * (u : ℝ) ≤ s := by
  obtain ⟨k,hk⟩ := exists_nat_gt (11 / ε)
  let q := k+2
  refine ⟨max (48*q^2) ((8*q^2)^q), fun u hu S s ok hb => ?_⟩
  have h := lower ok hb (show 2 ≤ q by unfold q; omega) (le_trans (le_max_left _ _) hu)
    (le_trans (le_max_right _ _) hu)
  have h' : 5 * ((q : ℝ)*u) ≤ (q : ℝ)*s + 11*(u : ℝ) := by exact_mod_cast h
  have hq : 0 < (q : ℝ) := by unfold q; positivity
  have hscale : 11 ≤ (q : ℝ) * ε :=
    (div_le_iff₀ he).mp (hk.le.trans (Nat.cast_le.mpr (Nat.le_add_right k 2)))
  apply le_of_mul_le_mul_left _ hq
  linarith [mul_le_mul_of_nonneg_right hscale (Nat.cast_nonneg (α := ℝ) u)]

#print axioms honest
#print axioms countLocal
#print axioms bound
#print axioms lower
#print axioms asymptotic
end
end SlqWindow
