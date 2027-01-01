import Blocks
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

/- A single family of right factors is shared across all the terms of each type. -/
namespace ShiftGroup
open ShiftBlock
noncomputable section

variable {I K : Type} {M C A B : I → K → ℝ} {n : ℕ}

def exceptional (M C : I → K → ℝ) (i : Fin n) (x : Fin n → I) (y : Fin n → K) : ℝ :=
  ∏ j, if j = i then C (x j) (y j) else M (x j) (y j)

/-- Conical combinations of rows with at most one exceptional coordinate. -/
inductive Made (M C : I → K → ℝ) (n : ℕ) : ((Fin n → K) → ℝ) → Prop
  | zero : Made M C n (fun _ => 0)
  | plain (x) : Made M C n (copies M n x)
  | single (i) (x) : Made M C n (exceptional M C i x)
  | add {f g} : Made M C n f → Made M C n g → Made M C n (fun y => f y + g y)
  | scale {f} {a : ℝ} : Made M C n f → 0 ≤ a → Made M C n (fun y => a * f y)

theorem combination {T : Type} [Fintype T] (w : T → ℝ) (f : T → (Fin n → K) → ℝ)
    (hw : ∀ t, 0 ≤ w t) (hf : ∀ t, Made M C n (f t)) :
    Made M C n (fun y => ∑ t, w t * f t y) := by
  classical
  suffices h : ∀ s : Finset T, Made M C n (fun y => ∑ t ∈ s, w t * f t y) from h _
  intro s
  induction s using Finset.induction_on with
  | empty => simpa using (Made.zero (M := M) (C := C) (n := n))
  | @insert t s ht ih =>
    simp only [Finset.sum_insert ht]
    exact ((hf t).scale (hw t)).add ih

theorem prepend (z : I) {f} (hf : Made M C n f) :
    Made M C (n+1) (fun y => M z (y 0) * f (y ∘ Fin.succ)) := by
  induction hf with
  | zero => simp only [mul_zero]; exact .zero
  | plain x =>
    convert Made.plain (M := M) (C := C) (n := n+1) (Fin.cons z x) using 1
    funext y
    simp [copies, Fin.prod_univ_succ, Function.comp_def]
  | single i x =>
    convert Made.single (M := M) (C := C) i.succ (Fin.cons z x) using 1
    funext y
    simp [exceptional, Fin.prod_univ_succ, Function.comp_def, Ne.symm (Fin.succ_ne_zero i)]
  | add _ _ ih jh => simp only [mul_add]; exact ih.add jh
  | scale _ ha ih =>
    convert ih.scale ha using 1
    funext y
    ring

variable [Fintype I]

def Image (A M : I → K → ℝ) : Prop :=
  ∃ U : I → I → ℝ, (∀ x z, 0 ≤ U x z) ∧ ∀ x y, A x y = ∑ z, U x z * M z y

theorem Image.pre (ha : Image A M) (x : I) {f} (hf : Made M C n f) :
    Made M C (n+1) (fun y => A x (y 0) * f (y ∘ Fin.succ)) := by
  obtain ⟨U,hu,he⟩ := ha
  simp only [he, Finset.sum_mul, mul_assoc]
  exact combination (U x) _ (hu x) (fun z => prepend z hf)

theorem Image.allRows (ha : Image A M) (x : Fin n → I) :
    Made M C n (copies A n x) := by
  induction n with
  | zero =>
    convert Made.plain (M := M) (C := C) x using 1
  | succ n ih =>
    convert ha.pre (x 0) (ih (x ∘ Fin.succ)) using 1
    funext y
    exact copies_succ A x y

theorem Image.head (ha : Image A M) (x : Fin (n+1) → I) :
    Made M C (n+1) (fun y => C (x 0) (y 0) * copies A n (x ∘ Fin.succ) (y ∘ Fin.succ)) := by
  obtain ⟨U,hu,he⟩ := ha
  let w (z : Fin n → I) := ∏ i, U (x i.succ) (z i)
  have hw (z : Fin n → I) : 0 ≤ w z := Finset.prod_nonneg fun i _ => hu _ _
  have e := combination w (fun z => exceptional M C 0 (Fin.cons (x 0) z)) hw
    (fun z => Made.single 0 (Fin.cons (x 0) z))
  convert e using 1
  funext y
  simp only [copies, he, Fintype.prod_sum, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro z _
  simp [exceptional, Fin.prod_univ_succ, Finset.prod_mul_distrib, w, Function.comp_def]
  ring


theorem gapsMade (ha : Image A M) (hb : Image B M) {e : ℝ}
    (he : 0 ≤ e) (h : (n : ℝ)*e ≤ 1) (x : Fin n → I) :
    Made M (fun i k => A i k - B i k) n (lowerGap A B e n x) ∧
    Made M (fun i k => A i k - B i k) n (upperGap A B e n x) := by
  induction n with
  | zero =>
    unfold lowerGap upperGap
    simp [copies, Made.zero]
  | succ j ih =>
    have hj : (j : ℝ)*e ≤ 1 := by push_cast at h; nlinarith
    obtain ⟨l,u⟩ := ih hj (x ∘ Fin.succ)
    constructor
    · have w := ((ha.pre (x 0) l).add ((hb.pre (x 0) u).scale he)).add
        ((ha.head x).scale he)
      convert w using 1
      funext y
      simp only [lowerGap, upperGap, copies_succ, shift, Nat.cast_add, Nat.cast_one]
      ring
    · have h' := mul_nonneg he (sub_nonneg.mpr hj)
      have w := ((ha.pre (x 0) u).add ((hb.pre (x 0) l).scale he)).add
        ((hb.pre (x 0) (ha.allRows (x ∘ Fin.succ))).scale h')
      convert w using 1
      funext y
      simp only [lowerGap, upperGap, copies_succ, shift]
      ring

theorem shifted (ha : Image A M) (hb : Image B M) {e : ℝ}
    (he : 0 ≤ e) (h : (n : ℝ)*e ≤ 1) (x : Fin n → I) :
    Made M (fun i k => A i k - B i k) n (copies (shift A B e) n x) := by
  have hx := (gapsMade ha hb he h x).1
  convert hx.add ((ha.allRows x).scale (sub_nonneg.mpr h)) using 1
  funext y
  simp [lowerGap]

/-- A fixed list of right factors can be used by every generated row. -/
def Uses {T Y : Type} [Fintype T] (v : T → Y → ℝ) (f : Y → ℝ) :=
  ∃ u : T → ℝ, (∀ t, 0 ≤ u t) ∧ ∀ y, f y = ∑ t, u t * v t y

omit [Fintype I] in
theorem extend {T : Type} [Fintype T] (v : T → (Fin n → K) → ℝ)
    (hp : ∀ x, Uses v (copies M n x)) (hd : ∀ i x, Uses v (exceptional M C i x))
    {f} (hf : Made M C n f) : Uses v f := by
  induction hf with
  | zero => exact ⟨fun _ => 0, by simp, by simp⟩
  | plain x => exact hp x
  | single i x => exact hd i x
  | add _ _ ih jh =>
    obtain ⟨u,hu,eu⟩ := ih
    obtain ⟨w,hw,ew⟩ := jh
    exact ⟨fun t => u t + w t, fun t => add_nonneg (hu t) (hw t),
      by simp [eu, ew, add_mul, Finset.sum_add_distrib]⟩
  | @scale z a _ ha ih =>
    obtain ⟨u,hu,eu⟩ := ih
    exact ⟨fun t => a * u t, fun t => mul_nonneg ha (hu t),
      by simp only [eu, Finset.mul_sum, mul_assoc, implies_true]⟩


omit [Fintype I] in
theorem jointWidth {r m s : ℕ} (hr : Width (copies M (n+1)) r)
    (hm : Width C m) (hs : Width (copies M n) s)
    {R : (Fin (n+1) → I) → (Fin (n+1) → K) → ℝ}
    (hf : ∀ x, Made M C (n+1) (R x)) :
    Width R (r + (n+1)*m*s) := by
  obtain ⟨T,ht,ct,u,v,hu,hv,et⟩ := hr
  obtain ⟨P,hp,cp,a,b,ha,hb,ep⟩ := hm
  obtain ⟨S,hs,cs,p,q,hp',hq,es⟩ := hs
  let J := T ⊕ (Fin (n+1) × P × S)
  let V : J → (Fin (n+1) → K) → ℝ := Sum.elim v (fun t y =>
    b t.2.1 (y t.1) * q t.2.2 (y ∘ t.1.succAbove))
  have plain (x) : Uses V (copies M (n+1) x) := by
    refine ⟨Sum.elim (fun t => u t x) (fun _ => 0), ?_, ?_⟩
    · rintro (t | t)
      exact hu t x
      exact le_rfl
    · intro y
      simp [J, Fintype.sum_sum_type, V, et]
  have single (i : Fin (n+1)) (x) : Uses V (exceptional M C i x) := by
    refine ⟨Sum.elim (fun _ => 0) (fun t =>
      if i = t.1 then a t.2.1 (x i) * p t.2.2 (x ∘ i.succAbove) else 0), ?_, ?_⟩
    · rintro (t | t)
      exact le_rfl
      change 0 ≤ if i = t.1 then _ else (0 : ℝ)
      split
      · exact mul_nonneg (ha _ _) (hp' _ _)
      · exact le_rfl
    · intro y
      have ex : exceptional M C i x y =
          C (x i) (y i) * copies M n (x ∘ i.succAbove) (y ∘ i.succAbove) := by
        rw [exceptional, Fin.prod_univ_succAbove _ i]
        simp [copies, Fin.succAbove_ne]
      rw [ex, ep, es]
      simp only [J, V, Fintype.sum_sum_type, Fintype.sum_prod_type, Sum.elim_inl, Sum.elim_inr,
        zero_mul, Finset.sum_const_zero, zero_add]
      rw [Finset.sum_eq_single i]
      · rw [Finset.sum_mul]
        simp only [if_true, Finset.mul_sum]
        apply Finset.sum_congr rfl
        intro t _
        apply Finset.sum_congr rfl
        intro z _
        ring
      · intro j _ hj; simp [Ne.symm hj]
      · simp
  choose U hU he using fun x => extend V plain single (hf x)
  refine ⟨J,inferInstance,?_,fun t x => U x t,V,fun t x => hU x t,?_,he⟩
  · simp only [J, Fintype.card_sum, Fintype.card_prod, Fintype.card_fin, mul_assoc]
    exact Nat.add_le_add ct (Nat.mul_le_mul_left _ (Nat.mul_le_mul cp cs))
  · rintro (t | t) y
    · exact hv _ _
    · exact mul_nonneg (hb _ _) (hq _ _)

/-- Bound (3). Both maps act on the same side of the same matrix. -/
theorem group {r m s : ℕ} (ha : Image A M) (hb : Image B M)
    (hr : Width (copies M (n+1)) r)
    (hm : Width (fun x y => A x y - B x y) m) (hs : Width (copies M n) s)
    {e : ℝ} (he : 0 ≤ e) (h : (↑(n+1 : ℕ) : ℝ)*e ≤ 1) :
    Width (copies (shift A B e) (n+1)) (r + (n+1)*m*s) :=
  jointWidth hr hm hs (shifted ha hb he h)

#print axioms group

end
end ShiftGroup
