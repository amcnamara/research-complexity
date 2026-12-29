import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

/-!
A certificate is a finite linear combination of indicators from a family C.
The bound on its absolute coefficient sum may be loose. In the application C
contains the empty cube and every refinement of an original violation. Thus C
is closed under pointwise product. A family of functions from hardwiring the
helper bits covers every point by the value 1, with no sign assumptions.
-/
namespace Hardwiring

variable {X I : Type*} {C : (X → ℝ) → Prop}

inductive Cost (C : (X → ℝ) → Prop) : (X → ℝ) → ℝ → Prop
  | zero {a : ℝ} (ha : 0 ≤ a) : Cost C (fun _ => 0) a
  | atom {v : X → ℝ} {c a : ℝ} (hv : C v) (hc : |c| ≤ a) :
      Cost C (fun x => c * v x) a
  | add {f g : X → ℝ} {a b : ℝ} (p : Cost C f a) (q : Cost C g b) :
      Cost C (fun x => f x + g x) (a+b)

variable {f g : X → ℝ} {a b : ℝ}

theorem Cost.nonneg (p : Cost C f a) : 0 ≤ a := by
  induction p with
  | zero ha => exact ha
  | atom _ hc => exact (abs_nonneg _).trans hc
  | add _ _ ih ik => exact add_nonneg ih ik

theorem Cost.neg (p : Cost C f a) : Cost C (fun x => -(f x)) a := by
  induction p with
  | zero ha => simpa using (Cost.zero (C := C) ha)
  | @atom v c a hv hc =>
    simpa only [neg_mul] using (Cost.atom (c := -c) hv (by rw [abs_neg]; exact hc) :
      Cost C _ a)
  | add _ _ ih ik => simpa only [neg_add] using ih.add ik

def Closed (C : (X → ℝ) → Prop) :=
  ∀ v w, C v → C w → C (fun x => v x * w x)

theorem Cost.mul (p : Cost C f a) (q : Cost C g b) (cl : Closed C) :
    Cost C (fun x => f x * g x) (a*b) := by
  induction p with
  | zero ha => simpa using (Cost.zero (C := C) (mul_nonneg ha q.nonneg))
  | add _ _ ih ik => simpa only [add_mul] using ih.add ik
  | @atom v c a hv hc =>
    have ha := (abs_nonneg _).trans hc
    induction q with
    | zero hb => simpa using (Cost.zero (C := C) (mul_nonneg ha hb))
    | add _ _ ih ik => simpa only [mul_add] using ih.add ik
    | @atom w d b hw hd =>
      have h : |c*d| ≤ a*b := by
        rw [abs_mul]
        exact mul_le_mul hc hd (abs_nonneg _) ha
      simpa only [mul_mul_mul_comm c d] using Cost.atom (cl v w hv hw) h

theorem combine (cl : Closed C) (F : I → X → ℝ) (A : ℝ)
    (bound : ∀ i, Cost C (F i) A) (l : List I) :
    ∃ H, Cost C H ((1+A)^l.length-1) ∧
      ∀ x, (∃ i ∈ l, F i x = 1) → H x = 1 := by
  induction l with
  | nil =>
    exact ⟨fun _ => 0, Cost.zero (by simp), by simp⟩
  | cons i l ih =>
    obtain ⟨H, p, hit⟩ := ih
    let G := fun x => F i x + H x + -(F i x * H x)
    refine ⟨G, ?_, ?_⟩
    · rw [List.length_cons, pow_succ, show
        (1+A)^l.length * (1+A)-1 =
        A + ((1+A)^l.length-1) + A*((1+A)^l.length-1) by ring]
      exact ((bound i).add p).add (((bound i).mul p cl).neg)
    · rintro x ⟨j, hj, he⟩
      rcases List.mem_cons.mp hj with rfl | hj
      · simp [G, he]
      · simp [G, hit x ⟨j, hj, he⟩]

theorem eliminate (cl : Closed C) (F : I → X → ℝ) (A : ℝ)
    (bound : ∀ i, Cost C (F i) A) (l : List I)
    (cover : ∀ x, ∃ i ∈ l, F i x = 1) :
    Cost C (fun _ => 1) ((1+A)^l.length-1) := by
  obtain ⟨H, p, hit⟩ := combine cl F A bound l
  have he : H = fun _ => 1 := funext fun x => hit x (cover x)
  rwa [he] at p

#print axioms Cost.mul
#print axioms eliminate
end Hardwiring
