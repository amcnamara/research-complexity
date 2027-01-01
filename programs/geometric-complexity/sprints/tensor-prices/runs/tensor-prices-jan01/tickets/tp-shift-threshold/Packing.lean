import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

/- Paid labels. Basic width operations follow tp-shift-joint/Joint.lean. -/
namespace Pack
noncomputable section

variable {I J : Type} {n r m : ℕ}

def Width (M : I → J → ℝ) (r : ℕ) : Prop :=
  ∃ (T : Type) (_ : Fintype T), Fintype.card T = r ∧
    ∃ (u : T → I → ℝ) (v : T → J → ℝ),
    (∀ t x, 0 ≤ u t x) ∧ (∀ t y, 0 ≤ v t y) ∧
    ∀ x y, M x y = ∑ t, u t x * v t y

variable {M N : I → J → ℝ}

theorem Width.add (h : Width M n) (g : Width N r) :
    Width (fun x y => M x y + N x y) (n+r) := by
  obtain ⟨T, ht, et, u, v, hu, hv, he⟩ := h
  obtain ⟨U, hs, es, p, q, hp, hq, hf⟩ := g
  refine ⟨T ⊕ U, inferInstance, by rw [Fintype.card_sum, et, es],
    Sum.elim u p, Sum.elim v q, ?_, ?_, ?_⟩
  · rintro (t | t) x
    exacts [hu t x, hp t x]
  · rintro (t | t) y
    exacts [hv t y, hq t y]
  · intro x y
    dsimp only
    rw [he, hf, Fintype.sum_sum_type]
    rfl

theorem Width.pull {U V : Type} (h : Width M n) (f : U → I) (g : V → J) :
    Width (fun x y => M (f x) (g y)) n := by
  obtain ⟨T, ht, et, u, v, hu, hv, he⟩ := h
  exact ⟨T, ht, et, fun t x => u t (f x), fun t y => v t (g y),
    fun t x => hu t (f x), fun t y => hv t (g y), fun x y => he (f x) (g y)⟩

theorem Width.transpose (h : Width M n) : Width (fun y x => M x y) n := by
  obtain ⟨T, ht, et, u, v, hu, hv, he⟩ := h
  exact ⟨T, ht, et, v, u, hv, hu, fun y x => by
    dsimp only; rw [he]; exact Finset.sum_congr rfl (fun _ _ => mul_comm _ _)⟩

theorem Width.byRow {A : Type} [Fintype A] [DecidableEq A]
    (a : I → A) (v : A → J → ℝ) (h : ∀ t y, 0 ≤ v t y) :
    Width (fun x y => v (a x) y) (Fintype.card A) := by
  exact ⟨A, inferInstance, rfl, fun t x => if a x = t then 1 else 0, v,
    fun t x => by dsimp only; split <;> norm_num, h, fun x y => by simp [ite_mul]⟩

theorem Width.atom (u : I → ℝ) (v : J → ℝ) (hu : ∀ x, 0 ≤ u x) (hv : ∀ y, 0 ≤ v y) :
    Width (fun x y => u x * v y) 1 :=
  ⟨Unit, inferInstance, Fintype.card_unit, fun _ => u, fun _ => v, fun _ => hu,
    fun _ => hv, by simp⟩

theorem Width.scale (h : Width M n) {t : ℝ} (ht : 0 ≤ t) :
    Width (fun x y => t * M x y) n := by
  obtain ⟨T, ht', et, u, v, hu, hv, he⟩ := h
  refine ⟨T, ht', et, fun i x => t * u i x, v, fun i x => mul_nonneg ht (hu i x), hv, ?_⟩
  intro x y
  simp only [he, Finset.mul_sum, mul_assoc]

def cap (k : ℕ) : ℝ := 2^(k+1)
abbrev Signs (k : ℕ) := Fin k → Bool

def code : (k : ℕ) → Signs k → ℝ
  | 0, _ => 1
  | k+1, s => cap k + if s 0 then code k (s ∘ Fin.succ) else -code k (s ∘ Fin.succ)

theorem rangeCode (k : ℕ) (s : Signs k) :
    1 ≤ code k s ∧ code k s ≤ cap k - 1 := by
  induction k with
  | zero => norm_num [code, cap]
  | succ k ih =>
    have h := ih (s ∘ Fin.succ)
    have hc : cap (k+1) = cap k * 2 := by unfold cap; rw [pow_succ]
    rw [code, hc]
    split <;> constructor <;> linarith

def pos (b : Bool) (t : ℝ) : ℝ := if b then t else 0
def negPart (b : Bool) (t : ℝ) : ℝ := if b then 0 else t

lemma splitStep (b c : Bool) (p a d u v : ℝ) :
    ((p + if b then u else -u) - (p + if c then v else -v))^2 -
        4*(a*d) =
    (u-v)^2 + 4*((pos b u-a)*negPart c v + a*(negPart c v-d) + negPart b u*pos c v) := by
  cases b <;> cases c <;> simp [pos, negPart] <;> ring

/-- Charges on the positive side of a fold are met by its positive distance. -/
def Fits {k : ℕ} (b : Bool) (s : I → Signs k) (c : I → Fin k → ℝ) :=
  ∀ x j, 0 ≤ c x j ∧ c x j ≤ if s x j = b then 1 else 0

theorem foldList (k : ℕ) (s : I → Signs k) (t : J → Signs k)
    (a : I → Fin k → ℝ) (d : J → Fin k → ℝ)
    (ha : Fits true s a) (hd : Fits false t d) :
    Width (fun x y => (code k (s x) - code k (t y))^2 - 4*∑ j, a x j*d y j) (3*k) := by
  induction k with
  | zero =>
    exact ⟨Empty, inferInstance, by simp, fun _ _ => 0, fun _ _ => 0, by simp,
      by simp, by simp [code]⟩
  | succ k ih =>
    let u (x : I) := code k (s x ∘ Fin.succ)
    let v (y : J) := code k (t y ∘ Fin.succ)
    have hu (x : I) : 1 ≤ u x := (rangeCode _ _).1
    have hv (y : J) : 1 ≤ v y := (rangeCode _ _).1
    have h1 (x : I) : 0 ≤ pos (s x 0) (u x) - a x 0 := by
      have g := (ha x 0).2
      unfold pos
      split <;> rename_i hb <;> simp [hb] at g <;> linarith [hu x]
    have h2 (y : J) : 0 ≤ negPart (t y 0) (v y) - d y 0 := by
      have g := (hd y 0).2
      unfold negPart
      cases hb : t y 0 <;> simp [hb] at g ⊢ <;> linarith [hv y]
    have h3 (x : I) : 0 ≤ negPart (s x 0) (u x) := by
      unfold negPart
      split <;> linarith [hu x]
    have h4 (y : J) : 0 ≤ pos (t y 0) (v y) := by
      unfold pos
      split <;> linarith [hv y]
    have p := Width.atom _ _ h1 (fun y => show 0 ≤ negPart (t y 0) (v y) by
      linarith [h2 y, (hd y 0).1])
    have q := Width.atom _ _ (fun x => (ha x 0).1) h2
    have r := Width.atom _ _ h3 h4
    have tail := ih (fun x => s x ∘ Fin.succ) (fun y => t y ∘ Fin.succ)
      (fun x j => a x j.succ) (fun y j => d y j.succ)
      (fun x j => ha x j.succ) (fun y j => hd y j.succ)
    rw [show 3*(k+1) = 3*k + (1+1+1) by omega]
    convert tail.add (((p.add q).add r).scale (show (0:ℝ) ≤ 4 by norm_num)) using 1
    funext x y
    simp only [code, Fin.sum_univ_succ, u, v]
    linear_combination splitStep (s x 0) (t y 0) (cap k) (a x 0) (d y 0)
      (code k (s x ∘ Fin.succ)) (code k (t y ∘ Fin.succ))

#print axioms Pack.foldList

def diff {k : ℕ} (x y : Fin k) : ℝ := if x = y then 0 else 1

theorem Width.byWeightedColumn {k : ℕ} (c : J → Fin k) (v : Fin k → I → ℝ)
    (w : J → ℝ) (hv : ∀ t x, 0 ≤ v t x) (hw : ∀ y, 0 ≤ w y) :
    Width (fun x y => w y * v (c y) x) k := by
  refine ⟨Fin k, inferInstance, Fintype.card_fin _, v,
    fun t y => if c y = t then w y else 0, hv, ?_, ?_⟩
  · intro t y
    dsimp only
    split
    exacts [hw y, le_rfl]
  · intro x y
    simp [mul_ite, mul_comm]

lemma sqBound {p a b : ℝ} (ha : 0 ≤ a) (ha' : a ≤ p)
    (hb : 0 ≤ b) (hb' : b ≤ p) : (a-b)^2 ≤ p^2 := by
  nlinarith [mul_nonneg (show 0 ≤ p-(a-b) by linarith) (show 0 ≤ p+(a-b) by linarith)]

theorem firstTwo {k : ℕ} {p : ℝ} (hp : 0 < p)
    (z : Fin k → Fin k → ℝ) (hz : ∀ i j, 0 ≤ z i j ∧ z i j ≤ p)
    (a b : I → Fin k) (f g : J → Fin k) :
    Width (fun x y => p^2*(diff (a x) (f y) + diff (b x) (g y)) -
      (z (a x) (b x) - z (f y) (g y))^2) (3*k) := by
  let v (i : Fin k) (y : J) := p^2 * diff i (f y) - (z i (g y) - z (f y) (g y))^2
  let u (t : ℝ) (j : Fin k) (x : I) := p^2 * diff (b x) j -
    (z (a x) (b x) - t)^2 + (z (a x) j - t)^2
  have hv (i y) : 0 ≤ v i y := by
    unfold v diff
    split
    · rename_i e
      simp [e]
    · rw [mul_one]
      exact sub_nonneg.mpr (sqBound (hz _ _).1 (hz _ _).2 (hz _ _).1 (hz _ _).2)
  have hu (t : ℝ) (ht : 0 ≤ t) (ht' : t ≤ p) (j x) : 0 ≤ u t j x := by
    unfold u diff
    split
    · rename_i e
      rw [e, mul_zero]
      linarith
    · rw [mul_one]
      exact add_nonneg (sub_nonneg.mpr (sqBound (hz _ _).1 (hz _ _).2 ht ht')) (sq_nonneg _)
  have a0 := Width.byRow a v hv
  rw [Fintype.card_fin] at a0
  have b0 := Width.byWeightedColumn g (u 0) (fun y => 1 - z (f y) (g y)/p)
    (hu 0 le_rfl hp.le) (fun y => sub_nonneg.mpr ((div_le_one hp).mpr (hz _ _).2))
  have b1 := Width.byWeightedColumn g (u p) (fun y => z (f y) (g y)/p)
    (hu p hp.le le_rfl) (fun y => div_nonneg (hz _ _).1 hp.le)
  rw [show 3*k = k+k+k by omega]
  convert (a0.add b0).add b1 using 1
  funext x y
  dsimp only [v, u]
  field_simp
  ring

def hit {k : ℕ} (x y : Fin k) : ℝ := if x = y then 1 else 0

lemma valid {k : ℕ} (b : Bool) (s : I → Signs k) (c : I → Fin k)
    (h : ∀ x, s x (c x) = b) : Fits b s (fun x => hit (c x)) := by
  intro x j
  dsimp only [hit]
  by_cases e : c x = j
  · simp [← e, h]
  · rw [if_neg e]
    split <;> norm_num

lemma coincident {k : ℕ} (c d : Fin k) :
    ∑ j, hit c j * hit d j = 1 - diff c d := by
  simp only [hit, ite_mul, one_mul, zero_mul, Finset.sum_ite_eq,
    Finset.mem_univ, if_true, diff]
  by_cases h : c = d
  · simp [h]
  · simp [h, Ne.symm h]

/-- Three arbitrary letters, all three lists priced, after a positive shift. -/
theorem three {k : ℕ} (F : Fin k → Fin k → Signs k)
    (a b c : I → Fin k) (f g l : J → Fin k)
    (yes : ∀ x, F (a x) (b x) (c x) = true)
    (no : ∀ y, F (f y) (g y) (l y) = false) :
    Width (fun x y => diff (a x) (f y) + diff (b x) (g y) + diff (c x) (l y)
      - 4/(cap k)^2) (7*k) := by
  have hp : 0 < cap k := by unfold cap; positivity
  have hp' : 2 ≤ cap k := by
    unfold cap
    rw [pow_succ]
    linarith [one_le_pow₀ (show (1:ℝ) ≤ 2 by norm_num) (n := k)]
  have h1 := firstTwo hp (fun i j => code k (F i j)) (by
    intro i j
    constructor <;> linarith [(rangeCode k (F i j)).1, (rangeCode k (F i j)).2]) a b f g
  have h2 := foldList k (fun x => F (a x) (b x)) (fun y => F (f y) (g y))
    (fun x => hit (c x)) (fun y => hit (l y))
    (valid true _ c yes) (valid false _ l no)
  have h3 := Width.byRow c (fun i y => diff i (l y))
    (by intro i y; dsimp only [diff]; split <;> norm_num)
  rw [Fintype.card_fin] at h3
  have h := ((h1.add h2).add (h3.scale (show 0 ≤ cap k ^ 2 - 4 by nlinarith))).scale
    (show 0 ≤ 1 / cap k ^ 2 by positivity)
  rw [show 7*k = 3*k+3*k+k by omega]
  convert h using 1
  funext x y
  simp only [coincident]
  field_simp
  ring

#print axioms Pack.firstTwo
#print axioms Pack.three

end
end Pack
