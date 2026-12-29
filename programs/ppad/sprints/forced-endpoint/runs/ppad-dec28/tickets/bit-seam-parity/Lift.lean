import Mathlib.Algebra.BigOperators.Group.Finset.Powerset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Tactic.Ring

/- Exact binary Newton expansion of an integer signed sum.
   No promises on the individual Boolean coordinates are used. -/
namespace SignedLift

abbrev F := ZMod 2

lemma twice (x : F) : x+x=0 := by
  rw [← two_mul, show (2:F) = 0 by decide, zero_mul]

lemma cancel (x y : F) : x + (x+y) = y := by
  rw [← add_assoc, twice, zero_add]

/-- Integer binomials modulo two, including negative arguments. -/
def C (z : ℤ) (i : ℕ) : F :=
  if 0 ≤ z then z.toNat.choose i else ((-z).toNat+i-1).choose i

lemma base (z : ℤ) : C z 0 = 1 := by simp [C]

lemma positive (t i : ℕ) : C t i = (t.choose i : F) := by simp [C]

lemma step (z : ℤ) (i : ℕ) :
    C (z+1) (i+1) = C z (i+1) + C z i := by
  by_cases h : 0 ≤ z
  · simp only [C, if_pos h, if_pos (show 0 ≤ z+1 by omega)]
    rw [show (z+1).toNat=z.toNat+1 by omega, Nat.choose_succ_succ, Nat.cast_add, add_comm]
  by_cases e : z = -1
  · subst z
    simp [C, show ∀ a : ℕ, 1+a-1=a by intro; omega, twice]
  simp only [C, if_neg h, if_neg (show ¬0 ≤ z+1 by omega)]
  have eq : (-(z+1)).toNat+(i+1)-1 = (-z).toNat+i-1 := by omega
  rw [eq, show (-z).toNat+(i+1)-1 = (-z).toNat+i-1+1 by omega,
      Nat.choose_succ_succ, Nat.cast_add, add_comm _ ((Nat.choose _ (i+1) : ℕ) : F)]
  rw [add_assoc, twice, add_zero]

def diff (f : ℕ → F) (t : ℕ) := f t + f (t+1)

def coeff : ℕ → (ℕ → F) → F
  | 0, f => f 0
  | i+1, f => coeff i (diff f)

lemma delta (i : ℕ) (f : ℕ → F) :
    coeff (i+1) f = coeff i f + coeff i (fun t => f (t+1)) := by
  induction i generalizing f with
  | zero => rfl
  | succ i ih => exact ih (diff f)

lemma zeroCoeff (i : ℕ) : coeff i (fun _ => 0) = 0 := by
  induction i with
  | zero => rfl
  | succ i ih => rw [delta, ih, zero_add]

def point (x t : ℕ) : F := if t = x then 1 else 0

lemma pointCoeff (i x : ℕ) : coeff i (point x) = (i.choose x : F) := by
  induction i generalizing x with
  | zero =>
    cases x with
    | zero => simp [coeff, point]
    | succ x => simp [coeff, point]
  | succ i ih =>
    rw [delta, ih]
    cases x with
    | zero =>
      rw [show (fun t => point 0 (t+1)) = fun _ => 0 by funext t; simp [point], zeroCoeff]
      simp
    | succ x =>
      rw [show (fun t => point (x+1) (t+1)) = point x by funext t; simp [point],
          ih, Nat.choose_succ_succ, Nat.cast_add, add_comm]

def threshold (x t : ℕ) : F := if x < t then 1 else 0

theorem thresholdCoeff (i x : ℕ) :
    coeff (i+1) (threshold x) = (i.choose x : F) := by
  have h : diff (threshold x) = point x := by
    funext t
    rcases lt_trichotomy t x with h|h|h
    · simp [diff, threshold, point, show ¬x<t by omega,
            show ¬x<t+1 by omega, ne_of_lt h]
    · subst t; simp [diff, threshold, point]
    · simp [diff, threshold, point, h, show x<t+1 by omega, ne_of_gt h, twice]
  rw [coeff,h,pointCoeff]

def newton : ℕ → (ℕ → F) → ℤ → F
  | 0, f, _ => f 0
  | i+1, f, z => newton i f z + coeff (i+1) f * C z (i+1)

lemma shifted (m : ℕ) (f : ℕ → F) (z : ℤ) :
    newton (m+1) f (z+1) = newton (m+1) f z + newton m (diff f) z := by
  induction m with
  | zero =>
    simp only [newton, step, base, coeff]
    ring
  | succ m ih =>
    rw [newton, ih, newton.eq_2 f z (m+1), step, newton.eq_2 (diff f) z m]
    rw [coeff.eq_2 f (m+1)]
    ring

lemma atZero (m : ℕ) (f : ℕ → F) : newton m f 0 = f 0 := by
  induction m with
  | zero => rfl
  | succ i ih => simp [newton, ih, C]

theorem interpolate (m t : ℕ) (f : ℕ → F) (h : t ≤ m) : newton m f t = f t := by
  induction t generalizing m f with
  | zero => simpa using atZero m f
  | succ t ih =>
    cases m with
    | zero => omega
    | succ m =>
      rw [Nat.cast_succ, shifted, ih _ _ (by omega), ih _ _ (by omega), diff, cancel]

variable {Ω I : Type}

def lit (b : Bool) : F := if b then 1 else 0
def one (b : Bool) : ℤ := if b then 1 else 0

/-- Affine shift and a list of arbitrarily signed observed bits. -/
inductive Score (get : I → Ω → Bool) : (Ω → ℤ) → Prop
  | const (c : ℤ) : Score get (fun _ => c)
  | pos {s} (i : I) : Score get s → Score get (fun ω => s ω + one (get i ω))
  | neg {s} (i : I) : Score get s → Score get (fun ω => s ω - one (get i ω))

/-- Linear combinations of products of at most d observed coordinates.
    Repetition only increases this syntactic bound. -/
inductive Poly (get : I → Ω → Bool) : ℕ → (Ω → F) → Prop
  | const (d : ℕ) (v : F) : Poly get d (fun _ => v)
  | add {f g d} : Poly get d f → Poly get d g → Poly get d (fun ω => f ω + g ω)
  | scale {f d} (v : F) : Poly get d f → Poly get d (fun ω => v * f ω)
  | mul {f d} (i : I) : Poly get d f → Poly get (d+1) (fun ω => lit (get i ω) * f ω)
  | weaken {f d d'} : Poly get d f → d ≤ d' → Poly get d' f

variable {get : I → Ω → Bool} {s : Ω → ℤ}

lemma raise (z : ℤ) (b : Bool) (i : ℕ) :
    C (z + one b) (i+1) = C z (i+1) + lit b * C z i := by
  cases b <;> simp [lit,one,step]

lemma lower (z : ℤ) (b : Bool) (i : ℕ) :
    C (z - one b) (i+1) = C z (i+1) + lit b * C (z-1) i := by
  cases b with
  | false => simp [lit,one]
  | true =>
    have h := step (z-1) i
    rw [sub_add_cancel] at h
    simp only [one, lit, if_true, one_mul]
    rw [h, add_assoc, twice, add_zero]

theorem binomial (hs : Score get s) (c : ℤ) (i : ℕ) :
    Poly get i (fun ω => C (s ω + c) i) := by
  induction hs generalizing c i with
  | const z => exact .const i (C (z+c) i)
  | @pos s k _ ih =>
    cases i with
    | zero => simp only [base]; exact .const 0 1
    | succ i =>
      simp only [show ∀ a b : ℤ, a+b+c=a+c+b by intros; omega, raise]
      exact .add (ih c (i+1)) (.mul k (ih c i))
  | @neg s k _ ih =>
    cases i with
    | zero => simp only [base]; exact .const 0 1
    | succ i =>
      simp only [show ∀ a b : ℤ, a-b+c=a+c-b by intros; omega, lower,
                 show ∀ a : ℤ, a+c-1=a+(c-1) by intros; omega]
      exact .add (ih c (i+1)) (.mul k (ih (c-1) i))

theorem lowTerms (hs : Score get s) (f : ℕ → F) (m d : ℕ)
    (drop : ∀ i, d < i → i ≤ m → coeff i f = 0) :
    Poly get d (fun ω => newton m f (s ω)) := by
  induction m with
  | zero => exact .const d (f 0)
  | succ m ih =>
    have prev := ih (fun i hi he => drop i hi (by omega))
    simp only [newton.eq_2]
    by_cases small : m+1 ≤ d
    · have b := binomial hs 0 (m+1)
      simp only [add_zero] at b
      exact .add prev (.scale _ (.weaken b small))
    · rw [drop _ (by omega) le_rfl]
      simpa using prev

/-- Shift the right charge by X. Only values between 0 and X+Y+1
    are prescribed. The witness polynomial also exists off that interval. -/
theorem lift (hs : Score get s) (X Y d : ℕ)
    (bound : ∀ x y : ℕ, x ≤ X → y ≤ Y → (x+y).choose x % 2 = 1 → x+y+1 ≤ d) :
    ∃ P, Poly get d P ∧ ∀ ω, 0 ≤ s ω → s ω ≤ (X:ℤ)+Y+1 →
      P ω = if (X:ℤ) < s ω then 1 else 0 := by
  refine ⟨fun ω => newton (X+Y+1) (threshold X) (s ω), lowTerms hs _ _ _ ?_, ?_⟩
  · intro i hi he
    cases i with
    | zero => omega
    | succ i =>
      rw [thresholdCoeff]
      apply (ZMod.natCast_zmod_eq_zero_iff_dvd _ _).mpr
      apply Nat.dvd_of_mod_eq_zero
      by_cases h : i < X
      · simp [Nat.choose_eq_zero_of_lt h]
      by_contra h'
      have live : (X+(i-X)).choose X % 2 = 1 := by
        rw [show X+(i-X)=i by omega]
        omega
      have := bound X (i-X) le_rfl (by omega) live
      omega
  · intro ω lo hi
    dsimp only
    rw [← Int.toNat_of_nonneg lo, interpolate _ _ _ (by omega)]
    unfold threshold
    split <;> split <;> first | rfl | omega

open Finset
variable {V : Type} [DecidableEq V]

def Stable {A : Type} (U B : Finset V) (g : Finset V → A) : Prop :=
  ∀ T ⊆ U, ∀ i ∈ U, i ∉ B → g (insert i T) = g T

lemma missing {U B : Finset V} {g : Finset V → F}
    (h : Stable U B g) (small : B.card < U.card) :
    ∑ T ∈ U.powerset, g T = 0 := by
  obtain ⟨i,hi,hb⟩ := not_subset.mp (show ¬ U ⊆ B by
    intro sub
    exact (Nat.not_le_of_lt small) (card_le_card sub))
  rw [← insert_erase hi, sum_powerset_insert (show i ∉ U.erase i by simp)]
  have e : (∑ T ∈ (U.erase i).powerset, g (insert i T)) =
           ∑ T ∈ (U.erase i).powerset, g T := by
    refine sum_congr rfl fun T ht => h T ?_ i hi hb
    exact (mem_powerset.mp ht).trans (erase_subset _ _)
  rw [e, twice]

lemma vanishes {P : Ω → F} {d : ℕ} (rep : Poly get d P)
    (U : Finset V) (grid : Finset V → Ω)
    (locality : ∀ i, ∃ B : Finset V, B.card ≤ 1 ∧
      Stable U B (fun S => get i (grid S)))
    (W : Finset V → F) (B : Finset V) (reads : Stable U B W)
    (small : B.card + d < U.card) :
    ∑ T ∈ U.powerset, W T * P (grid T) = 0 := by
  induction rep generalizing W B with
  | const d c =>
    rw [← sum_mul, missing reads (by omega), zero_mul]
  | add _ _ a b =>
    simp only [mul_add, sum_add_distrib]
    rw [a W B reads small, b W B reads small, add_zero]
  | @scale f d c _ ih =>
    simp_rw [mul_left_comm (W _) c]
    rw [← mul_sum, ih W B reads small, mul_zero]
  | @mul f d i _ ih =>
    obtain ⟨A,hA,access⟩ := locality i
    simp only [← mul_assoc]
    refine ih (fun T => W T * lit (get i (grid T))) (B ∪ A) ?_ ?_
    · intro T ht k hk h
      exact congrArg₂ (· * ·) (reads T ht k hk (fun z => h (mem_union_left _ z)))
        (congrArg lit (access T ht k hk (fun z => h (mem_union_right _ z))))
    · have := card_union_le B A
      omega
  | weaken _ _ ih => exact ih W B reads (by omega)

lemma cubeSum (U : Finset V) (f : ℕ → F) :
    ∑ S ∈ U.powerset, f S.card = coeff U.card f := by
  induction U using Finset.induction_on generalizing f with
  | empty => simp [coeff]
  | @insert i U hi ih =>
    rw [sum_powerset_insert hi, ih f, card_insert_of_not_mem hi, delta]
    congr 1
    rw [← ih (fun t => f (t+1))]
    refine sum_congr rfl fun T ht => ?_
    rw [card_insert_of_not_mem (show i ∉ T from fun z => hi ((mem_powerset.mp ht) z))]

/-- An entire transcript of grids on a cube. All remaining indicators may
    be used, as long as each is stable outside at most one vote position. -/
theorem lowerBound {P : Ω → F} {d : ℕ} (rep : Poly get d P)
    (U : Finset V) (grid : Finset V → Ω)
    (locality : ∀ i, ∃ B : Finset V, B.card ≤ 1 ∧
      Stable U B (fun S => get i (grid S)))
    (X i : ℕ) (size : U.card = i+1) (odd : i.choose X % 2 = 1)
    (correct : ∀ S ⊆ U, P (grid S) = threshold X S.card) : i+1 ≤ d := by
  by_contra bad
  have z := vanishes rep U grid locality (fun _ => 1) ∅
    (by intro _ _ _ _ _; rfl) (by simp; omega)
  have a : (∑ S ∈ U.powerset, (1:F) * P (grid S)) =
      ∑ S ∈ U.powerset, threshold X S.card := by
    refine sum_congr rfl fun T ht => ?_
    rw [one_mul, correct T (mem_powerset.mp ht)]
  rw [a, cubeSum U (threshold X), size, thresholdCoeff,
      ← ZMod.natCast_mod, odd, Nat.cast_one] at z
  exact one_ne_zero z

#print axioms thresholdCoeff
#print axioms interpolate
#print axioms binomial
#print axioms lift
#print axioms lowerBound
end SignedLift
