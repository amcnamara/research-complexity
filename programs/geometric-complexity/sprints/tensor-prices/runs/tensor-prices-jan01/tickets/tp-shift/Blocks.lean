import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Pi
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/- Exact nonnegative product counts for fixed blocks of shifted matrices. -/
namespace ShiftBlock
noncomputable section

variable {I K : Type}

/-- Width counts labels, even those used with very small weights. -/
def Width (M : I → K → ℝ) (n : ℕ) : Prop :=
  ∃ (T : Type) (_ : Fintype T), Fintype.card T ≤ n ∧
    ∃ (u : T → I → ℝ) (v : T → K → ℝ),
    (∀ t x, 0 ≤ u t x) ∧ (∀ t y, 0 ≤ v t y) ∧
    ∀ x y, M x y = ∑ t, u t x * v t y

variable {A B : I → K → ℝ} {r s m n : ℕ}

theorem Width.weaken (h : Width A r) (hr : r ≤ s) : Width A s := by
  obtain ⟨T,hT,hc,rest⟩ := h
  exact ⟨T,hT,hc.trans hr,rest⟩

theorem Width.add (ha : Width A r) (hb : Width B s) :
    Width (fun x y => A x y + B x y) (r+s) := by
  obtain ⟨T,hT,hc,u,v,hu,hv,he⟩ := ha
  obtain ⟨U,hU,hd,p,q,hp,hq,hf⟩ := hb
  refine ⟨T ⊕ U, inferInstance, ?_, Sum.elim u p, Sum.elim v q, ?_, ?_, ?_⟩
  · rw [Fintype.card_sum]
    exact Nat.add_le_add hc hd
  · rintro (t | t) x
    exacts [hu t x, hp t x]
  · rintro (t | t) y
    exacts [hv t y, hq t y]
  · intro x y
    dsimp only
    rw [he, hf, Fintype.sum_sum_type]
    rfl

theorem Width.scale (ha : Width A r) {c : ℝ} (hc : 0 ≤ c) :
    Width (fun x y => c * A x y) r := by
  obtain ⟨T,hT,ht,u,v,hu,hv,he⟩ := ha
  refine ⟨T,hT,ht,fun t x => c * u t x,v,fun t x => mul_nonneg hc (hu t x),hv,?_⟩
  intro x y
  simp only [he, Finset.mul_sum, mul_assoc]

theorem Width.one : Width (fun (_ : I) (_ : K) => (1 : ℝ)) 1 := by
  exact ⟨Unit,inferInstance,le_of_eq Fintype.card_unit,fun _ _ => 1,fun _ _ => 1,
    by simp, by simp, by simp⟩

theorem Width.zero : Width (fun (_ : I) (_ : K) => (0 : ℝ)) 0 := by
  exact ⟨Empty,inferInstance,by simp,fun _ _ => 0,fun _ _ => 0,by simp,by simp,by simp⟩

theorem Width.prepend (ha : Width A r)
    {P : (Fin n → I) → (Fin n → K) → ℝ} (hb : Width P s) :
    Width (fun (x : Fin (n+1) → I) (y : Fin (n+1) → K) =>
      A (x 0) (y 0) * P (x ∘ Fin.succ) (y ∘ Fin.succ)) (r*s) := by
  obtain ⟨T,hT,hc,u,v,hu,hv,he⟩ := ha
  obtain ⟨U,hU,hd,p,q,hp,hq,hf⟩ := hb
  refine ⟨T × U, inferInstance, ?_,
    fun t x => u t.1 (x 0) * p t.2 (x ∘ Fin.succ),
    fun t y => v t.1 (y 0) * q t.2 (y ∘ Fin.succ), ?_, ?_, ?_⟩
  · rw [Fintype.card_prod]
    exact Nat.mul_le_mul hc hd
  · exact fun t x => mul_nonneg (hu _ _) (hp _ _)
  · exact fun t y => mul_nonneg (hv _ _) (hq _ _)
  · intro x y
    dsimp only
    rw [he, hf, Fintype.sum_prod_type, Finset.sum_mul]
    apply Finset.sum_congr rfl
    intro a _
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro b _
    ring

def copies (A : I → K → ℝ) (j : ℕ) (x : Fin j → I) (y : Fin j → K) : ℝ :=
  ∏ i, A (x i) (y i)

theorem copies_succ (A : I → K → ℝ) (x : Fin (n+1) → I) (y : Fin (n+1) → K) :
    copies A (n+1) x y = A (x 0) (y 0) * copies A n (x ∘ Fin.succ) (y ∘ Fin.succ) :=
  Fin.prod_univ_succ _

theorem Width.copies_of (ha : Width A r) (j : ℕ) : Width (copies A j) (r^j) := by
  induction j with
  | zero => simpa [copies] using (Width.one (I := Fin 0 → I) (K := Fin 0 → K))
  | succ j ih =>
    rw [pow_succ']
    simpa only [show copies A (j+1) = _ from funext fun x =>
      funext fun y => copies_succ A x y] using ha.prepend ih

def shift (A B : I → K → ℝ) (e : ℝ) (x : I) (y : K) : ℝ := A x y - e * B x y

/-- Two residual tables whose recurrences have only nonnegative coefficients. -/
def lowerGap (A B : I → K → ℝ) (e : ℝ) (j : ℕ) (x : Fin j → I) (y : Fin j → K) :=
  copies (shift A B e) j x y - (1 - j*e) * copies A j x y

def upperGap (A B : I → K → ℝ) (e : ℝ) (j : ℕ) (x : Fin j → I) (y : Fin j → K) :=
  copies A j x y - copies (shift A B e) j x y

def cost (r s m : ℕ) : ℕ → ℕ
  | 0 => 0
  | j+1 => r * cost r s m j + s * cost r s m j + m * r^j

theorem gaps (ha : Width A r) (hb : Width B s) (hc : Width (fun x y => A x y - B x y) m)
    (hsm : s ≤ m) {e : ℝ} (he : 0 ≤ e) (h : (n : ℝ)*e ≤ 1) :
    Width (lowerGap A B e n) (cost r s m n) ∧
    Width (upperGap A B e n) (cost r s m n) := by
  induction n with
  | zero =>
    have z := Width.zero (I := Fin 0 → I) (K := Fin 0 → K)
    unfold lowerGap upperGap
    simp [copies, cost, z]
  | succ j ih =>
    have hj : (j : ℝ)*e ≤ 1 := by push_cast at h; nlinarith
    obtain ⟨l,u⟩ := ih hj
    have p := ha.copies_of j
    rw [cost]
    constructor
    · have w := ((ha.prepend l).add ((hb.prepend u).scale he)).add ((hc.prepend p).scale he)
      convert w using 1
      funext x y
      simp only [lowerGap, upperGap, copies_succ, shift, Nat.cast_add, Nat.cast_one]
      ring
    · have h' := mul_nonneg he (sub_nonneg.mpr hj)
      have w := ((ha.prepend u).add ((hb.prepend l).scale he)).add
        (((hb.weaken hsm).prepend p).scale h')
      convert w using 1
      funext x y
      simp only [lowerGap, upperGap, copies_succ, shift]
      ring

theorem cost_bound (r s m j : ℕ) :
    cost r s m (j+1) ≤ (j+1)*m*(r+s)^j := by
  induction j with
  | zero => simp [cost]
  | succ j ih =>
    rw [cost]
    have hp := Nat.pow_le_pow_left (Nat.le_add_right r s) (j+1)
    calc
      _ ≤ r * ((j+1)*m*(r+s)^j) + s * ((j+1)*m*(r+s)^j) + m * (r+s)^(j+1) :=
        Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_left _ ih) (Nat.mul_le_mul_left _ ih))
          (Nat.mul_le_mul_left _ hp)
      _ = _ := by ring

/-- Fixed-block bound on the number of actual nonnegative rank-one summands. -/
theorem block (ha : Width A r) (hb : Width B s) (hc : Width (fun x y => A x y - B x y) m)
    (hsm : s ≤ m) {e : ℝ} (he : 0 ≤ e) (h : (↑(n+1 : ℕ) : ℝ)*e ≤ 1) :
    Width (copies (shift A B e) (n+1)) ((r+s)^(n+1) + (n+1)*m*(r+s)^n) := by
  have w := ((ha.copies_of (n+1)).scale (sub_nonneg.mpr h)).add (gaps ha hb hc hsm he h).1
  have hpow := Nat.pow_le_pow_left (Nat.le_add_right r s) (n+1)
  convert w.weaken (Nat.add_le_add hpow (cost_bound r s m n)) using 1
  funext x y
  simp only [lowerGap, add_sub_cancel]

#print axioms block

/-- The two sides may be any disjoint collections of words. -/
def hamming {N : ℕ} (a : I → Fin N → Bool) (b : K → Fin N → Bool) (x : I) (y : K) : ℝ :=
  ∑ i, if a x i = b y i then 0 else 1

theorem orientations {N : ℕ} (a : I → Fin N → Bool) (b : K → Fin N → Bool) :
    Width (hamming a b) (2*N) := by
  refine ⟨Fin N × Bool, inferInstance, ?_,
    fun t x => if a x t.1 = t.2 then 1 else 0,
    fun t y => if b y t.1 = t.2 then 0 else 1, ?_, ?_, ?_⟩
  · simp [Nat.mul_comm]
  · intro t x; dsimp only; split <;> simp
  · intro t y; dsimp only; split <;> simp
  · intro x y
    rw [hamming, Fintype.sum_prod_type]
    apply Finset.sum_congr rfl
    intro i _
    cases hx : a x i <;> cases hy : b y i <;> simp [Fintype.sum_bool, hx, hy]

theorem splitRows [Fintype I] {N : ℕ} (a : I → Fin N → Bool) (b : K → Fin N → Bool)
    (ha : Function.Injective a) (hd : ∀ x y, a x ≠ b y) :
    Width (fun x y => hamming a b x y - 1) (2^N) := by
  classical
  refine ⟨I, inferInstance, ?_, fun t x => if x = t then 1 else 0,
    fun t y => hamming a b t y - 1, ?_, ?_, ?_⟩
  · simpa using Fintype.card_le_of_injective a ha
  · intro t x; dsimp only; split <;> simp
  · intro t y
    apply sub_nonneg.mpr
    have h : ∃ i, a t i ≠ b y i := by
      by_contra hbad
      exact hd t y (funext fun i => Classical.byContradiction fun hi => hbad ⟨i,hi⟩)
    obtain ⟨i,hi⟩ := h
    have g := Finset.single_le_sum
      (f := fun j => if a t j = b y j then (0 : ℝ) else 1)
      (fun j _ => by dsimp only; split <;> simp) (Finset.mem_univ i)
    simpa [hamming, hi] using g
  · intro x y
    simp [ite_mul]

theorem count_bound (j : ℕ) :
    (2*(j+1)+1)^(j+1) + (j+1)*2^(j+1)*(2*(j+1)+1)^j ≤
      (2*(2*(j+1)+1))^(j+1) := by
  let r := 2*(j+1)+1
  have hp : 2 ≤ 2^(j+1) := by
    simpa using Nat.pow_le_pow_right (n := 2) (by decide) (Nat.succ_le_succ (Nat.zero_le j))
  have hc : r + (j+1)*2^(j+1) ≤ 2^(j+1)*r := by
    unfold r
    nlinarith [Nat.mul_le_mul_left j hp]
  change r^(j+1) + (j+1)*2^(j+1)*r^j ≤ (2*r)^(j+1)
  rw [mul_pow, pow_succ' r, ← Nat.mul_assoc, ← Nat.add_mul]
  exact Nat.mul_le_mul_right _ hc

/-- Use one fixed shift up to inverse input length. -/
theorem hammingBlock [Fintype I] {N : ℕ} (hN : 0 < N)
    (a : I → Fin N → Bool) (b : K → Fin N → Bool)
    (ha : Function.Injective a) (hd : ∀ x y, a x ≠ b y)
    {e : ℝ} (he : 0 ≤ e) (h : (N : ℝ)*e ≤ 1) :
    Width (copies (fun x y => hamming a b x y - e) N) ((2*(2*N+1))^N) := by
  cases N with
  | zero => exact False.elim (Nat.not_lt_zero _ hN)
  | succ j =>
    have hm : 1 ≤ (2 : ℕ)^(j+1) := Nat.one_le_pow _ _ (by decide)
    have w := block (orientations a b) Width.one (splitRows a b ha hd) hm he h
    have w' := w.weaken (count_bound j)
    unfold shift at w'
    simpa only [mul_one] using w'

/-- Any nonnegative base whose powers lower-bound every exact count (equivalently,
    a lower bound on the asymptotic nonnegative rank) obeys the linear ceiling. -/
theorem ceiling [Fintype I] {N : ℕ} (hN : 0 < N)
    (a : I → Fin N → Bool) (b : K → Fin N → Bool)
    (ha : Function.Injective a) (hd : ∀ x y, a x ≠ b y)
    {e : ℝ} (he : 0 ≤ e) (h : (N : ℝ)*e ≤ 1) {c : ℝ} (hc : 0 ≤ c)
    (bound : ∀ p k : ℕ, 0 < p → Width (copies (fun x y => hamming a b x y - e) p) k →
      c^p ≤ (k : ℝ)) : c ≤ 2*(2*(N : ℝ)+1) := by
  have hw := bound _ _ hN (hammingBlock hN a b ha hd he h)
  push_cast at hw
  exact (pow_le_pow_iff_left₀ hc (by positivity) hN.ne').mp hw

#print axioms hammingBlock
#print axioms ceiling

end
end ShiftBlock
