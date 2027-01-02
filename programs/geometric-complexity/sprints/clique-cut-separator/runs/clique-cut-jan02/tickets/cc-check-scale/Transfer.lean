import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

/-! Explicit nonnegative product counts on arbitrary row and column families.
The bits are indexed from the right, starting at 0. At length n, higher
indices are ignored. Zero products may be used for padding. -/
namespace CutTransfer
noncomputable section
variable {R S : Type} {F G : R → S → ℝ} {j k : ℕ}

inductive Cost : ℕ → (R → S → ℝ) → Prop where
| zero : Cost 0 (fun _ _ => 0)
| atom (a : R → ℝ) (b : S → ℝ) (ha : ∀ x, 0 ≤ a x) (hb : ∀ y, 0 ≤ b y) :
    Cost 1 (fun x y => a x * b y)
| add {r s : ℕ} {U V : R → S → ℝ} (hu : Cost r U) (hv : Cost s V) :
    Cost (r+s) (fun x y => U x y + V x y)

theorem Cost.same (h : Cost k F) (e : ∀ x y, F x y = G x y) : Cost k G :=
  (show F = G from funext fun x => funext (e x)) ▸ h

theorem Cost.scale (h : Cost k F) {c : ℝ} (hc : 0 ≤ c) : Cost k (fun x y => c * F x y) := by
  induction h with
  | zero => simpa using (Cost.zero (R := R) (S := S))
  | atom a b ha hb =>
    exact (Cost.atom (fun x => c * a x) b (fun x => mul_nonneg hc (ha x)) hb).same
      (fun _ _ => mul_assoc ..)
  | add _ _ i j => exact (i.add j).same fun _ _ => (mul_add ..).symm

theorem opposite (X : R → Bool) (Y : S → Bool) (a : R → ℝ) (b : S → ℝ)
    (ha : ∀ x, 0 ≤ a x) (hb : ∀ y, 0 ≤ b y) :
    Cost 2 (fun x y => if X x = Y y then 0 else a x * b y) := by
  have rect (s : Bool) := Cost.atom
    (fun x => if X x = s then a x else 0) (fun y => if Y y = !s then b y else 0)
    (fun x => by dsimp only; split; exacts [ha x, le_rfl])
    (fun y => by dsimp only; split; exacts [hb y, le_rfl])
  refine ((rect true).add (rect false)).same fun x y => ?_
  dsimp only
  cases X x <;> cases Y y <;> simp

abbrev Word := ℕ → Bool

def f (x : Word) : ℕ → ℝ
| 0 => 0
| n+1 => if x n then 2^n + f x n else -(2^n + f x n)

def h (x y : Word) : ℕ → ℝ
| 0 => 0
| n+1 => h x y n + if x n = y n then 0 else 1

def d (x y : Word) (n : ℕ) := (f x n - f y n)^2
def a (x : Word) (n : ℕ) := 2 * (2^n + f x n)

theorem bounds (x : Word) (n : ℕ) : 2 ≤ a x n ∧ a x n ≤ 2 * 2^(n+1) := by
  have aux (i : ℕ) : 1-2^i ≤ f x i ∧ f x i ≤ 2^i-1 := by
    induction i with
    | zero => simp [f]
    | succ i ih =>
      rw [f, pow_succ]
      split <;> constructor <;> linarith [show (0:ℝ) ≤ 2^i by positivity]
  unfold a
  rw [pow_succ]
  constructor <;> linarith [aux n]

theorem step (x y : Word) (n : ℕ) :
    d x y (n+1) = d x y n + if x n = y n then 0 else a x n * a y n := by
  unfold d a
  simp only [f]
  cases x n <;> cases y n <;> simp <;> ring

variable (X : R → Word) (Y : S → Word)
def H (n : ℕ) (x : R) (y : S) := h (X x) (Y y) n
def D (n : ℕ) (x : R) (y : S) := d (X x) (Y y) n

theorem charges (n : ℕ) (l c : ℝ) (hl : 2 * 2^n ≤ l) (hc : c ≤ 1) :
    Cost (4*n) (fun x y => D X Y n x y - c * H X Y n x y) ∧
    Cost (4*n) (fun x y => l^2 * H X Y n x y - D X Y n x y) := by
  unfold D H
  induction n with
  | zero => simp [d, f, h, Cost.zero]
  | succ n ih =>
    have left (x : R) := bounds (X x) n
    have right (y : S) := bounds (Y y) n
    obtain ⟨lo,hi⟩ := ih (by rw [pow_succ] at hl; linarith [show (0:ℝ) ≤ 2^n by positivity])
    have rect := opposite (fun x => X x n) (fun y => Y y n)
    rw [Nat.mul_succ]
    constructor
    · have r := rect (fun x => a (X x) n) (fun y => a (Y y) n - 1)
        (fun x => by dsimp only; linarith [left x]) (fun y => by dsimp only; linarith [right y])
      have s := rect (fun x => a (X x) n - c) (fun _ => 1)
        (fun x => by dsimp only; linarith [left x]) (fun _ => zero_le_one)
      refine (lo.add (r.add s)).same fun x y => ?_
      rw [step, h]
      split <;> ring
    · have r := rect (fun x => l - a (X x) n) (fun _ => l)
        (fun x => by dsimp only; linarith [left x]) (fun _ => le_trans (by positivity) hl)
      have s := rect (fun x => a (X x) n) (fun y => l - a (Y y) n)
        (fun x => by dsimp only; linarith [left x]) (fun y => by dsimp only; linarith [right y])
      refine (hi.add (r.add s)).same fun x y => ?_
      rw [step, h]
      split <;> ring

def shifted (U : R → S → ℝ) (w : ℕ) :=
  ∃ e : ℝ, 0 < e ∧ Cost w (fun x y => U x y - e)

def least (P : ℕ → Prop) (w : ℕ) := P w ∧ ∀ i, P i → w ≤ i

theorem optimized (n : ℕ)
    (wh : least (shifted (H X Y n)) j) (wd : least (shifted (D X Y n)) k) :
    j ≤ k + 4*n ∧ k ≤ j + 4*n := by
  let l : ℝ := 2 * 2^n
  have lp : 0 < l := by unfold l; positivity
  obtain ⟨lo,hi⟩ := charges X Y n l 1 le_rfl le_rfl
  obtain ⟨e,ep,he⟩ := wh.1
  obtain ⟨b,bp,hb⟩ := wd.1
  constructor
  · refine wh.2 _ ⟨b/l^2, by positivity, ?_⟩
    refine ((hb.add hi).scale (inv_nonneg.mpr (sq_nonneg l))).same fun x y => ?_
    field_simp
    ring
  · exact wd.2 _ ⟨e, ep, (he.add lo).same fun _ _ => by ring⟩

def Z (n : ℕ) (g : ℝ) (x : R) (y : S) := g^2 * D X Y n x y - 1

/-- The minimum Hamming width is realized with a large enough shift.
No restriction on the shift of a minimum D witness is needed. -/
theorem fixed (n : ℕ) {g e : ℝ} (gp : 0 < g) (floor : 1 ≤ g^2 * e)
    (wh : least (shifted (H X Y n)) j) (he : Cost j (fun x y => H X Y n x y - e))
    (wz : least (fun w => Cost w (Z X Y n g)) k) :
    j ≤ k + 4*n ∧ k ≤ j + 4*n := by
  let l : ℝ := 2 * 2^n
  have lp : 0 < l := by unfold l; positivity
  let c := (g^2 * e)⁻¹
  have prod : 0 < g^2 * e := lt_of_lt_of_le zero_lt_one floor
  have cp : 0 < c := inv_pos.mpr prod
  have cle : c ≤ 1 := (inv_le_one_of_one_le₀ floor)
  obtain ⟨lo,hi⟩ := charges X Y n l c le_rfl cle
  constructor
  · refine wh.2 _ ⟨(g*l)⁻¹ ^ 2, by positivity, ?_⟩
    have hsum := wz.1.add (hi.scale (sq_nonneg g))
    refine (hsum.scale (sq_nonneg (g*l)⁻¹)).same fun x y => ?_
    unfold Z
    field_simp
    ring
  · have cancel : g^2 * e * c = 1 := mul_inv_cancel₀ prod.ne'
    refine wz.2 _ ((((he.scale cp.le).add lo).scale (sq_nonneg g)).same fun x y => ?_)
    unfold Z
    linear_combination -cancel

/-- Expand the minor directly, including the constant shift. -/
theorem minor (g u v w p q r : ℝ) :
    let z := fun x y : ℝ => g^2 * (x - y)^2 - 1
    z u p * (z v q * z w r - z v r * z w q)
      - z u q * (z v p * z w r - z v r * z w p)
      + z u r * (z v p * z w q - z v q * z w p) =
    2*g^6 * ((v-u)*(w-u)*(w-v)) * ((q-p)*(r-p)*(r-q)) := by
  dsimp only
  ring

#print axioms minor
#print axioms charges
#print axioms optimized
#print axioms fixed
end
end CutTransfer
