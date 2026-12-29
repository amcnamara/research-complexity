import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Basic

/-! Functions on a product of finite choice sets. Use one common alphabet
and a surjection at each coordinate to model different lists of legal values.
Width d means an XOR of terms each reading at most d coordinates. -/
namespace Transcript
open Function
variable {I B : Type} [DecidableEq I]

def Reads (s : Finset I) (f : (I → B) → Bool) : Prop :=
  ∀ a b, (∀ i ∈ s, a i = b i) → f a = f b

inductive Width (d : ℕ) : ((I → B) → Bool) → Prop
  | term (s : Finset I) (f : (I → B) → Bool) (size : s.card ≤ d)
      (locality : Reads s f) : Width d f
  | add {f g : (I → B) → Bool} : Width d f → Width d g →
      Width d (fun a => f a ^^ g a)

variable {d e : ℕ} {f g : (I → B) → Bool}

omit [DecidableEq I] in
theorem constant (d : ℕ) (c : Bool) : Width d (fun _ : I → B => c) :=
  .term ∅ _ (by simp) (fun _ _ _ => rfl)

theorem product (hf : Width d f) (hg : Width e g) :
    Width (d+e) (fun a => f a && g a) := by
  induction hf with
  | term s f hs sf =>
    induction hg with
    | term t g ht tg =>
      refine Width.term (s ∪ t) _ ((Finset.card_union_le _ _).trans
        (Nat.add_le_add hs ht)) ?_
      intro a b eq
      dsimp only
      rw [sf a b (fun i hi => eq i (Finset.mem_union_left t hi)),
          tg a b (fun i hi => eq i (Finset.mem_union_right s hi))]
    | @add g h _ _ ih ik =>
      convert Width.add ih ik using 1
      funext a
      dsimp only
      cases f a <;> cases g a <;> cases h a <;> rfl
  | @add f j _ _ ih ik =>
    convert Width.add ih ik using 1
    funext a
    dsimp only
    cases f a <;> cases j a <;> cases g a <;> rfl

def diff (i : I) (u v : B) (f : (I → B) → Bool) (a : I → B) : Bool :=
  f (update a i u) ^^ f (update a i v)

theorem drop (hf : Width (d+1) f) (i : I) (u v : B) :
    Width d (diff i u v f) := by
  induction hf with
  | term s f hs sf =>
    by_cases mem : i ∈ s
    · refine Width.term (s.erase i) _ ?_ ?_
      · rw [Finset.card_erase_of_mem mem]
        omega
      intro a b eq
      have agree (w : B) : f (update a i w) = f (update b i w) := by
        apply sf
        intro j hj
        by_cases h : j = i
        · subst j
          rw [update_self, update_self]
        · simp [update_of_ne h, eq j (Finset.mem_erase.mpr ⟨h, hj⟩)]
      unfold diff
      rw [agree u, agree v]
    · have zero : diff i u v f = fun _ => false := by
        funext a
        have same : f (update a i u) = f (update a i v) := by
          apply sf
          intro j hj
          have h : j ≠ i := by rintro rfl; exact mem hj
          simp [update_of_ne h]
        simp [diff, same]
      rw [zero]
      exact constant _ _
  | @add f g _ _ ih ik =>
    convert Width.add ih ik using 1
    funext a
    unfold diff
    dsimp only
    cases f (update a i u) <;> cases f (update a i v) <;>
      cases g (update a i u) <;> cases g (update a i v) <;> rfl


omit [DecidableEq I] in
theorem zero_const (hf : Width 0 f) (a b : I → B) : f a = f b := by
  induction hf with
  | term s f hs sf =>
    apply sf
    have empty := Finset.card_eq_zero.mp (Nat.eq_zero_of_le_zero hs)
    simp [empty]
  | add _ _ ih ik => dsimp only; rw [ih, ik]

section Finite
variable [Fintype I]

theorem unchanged (fixed : ∀ i a v, f (update a i v) = f a)
    (a b : I → B) : f a = f b := by
  have together (s : Finset I) (x : I → B) (agr : ∀ j ∉ s, x j = b j) :
      f x = f b := by
    induction s using Finset.induction_on generalizing x with
    | empty =>
      have same : x = b := funext fun j => agr j (by simp)
      rw [same]
    | @insert i s _ ih =>
      rw [← fixed i x (b i)]
      apply ih
      intro j hj
      by_cases h : j = i
      · subst j
        rw [update_self]
      · rw [update_of_ne h]
        exact agr _ (by simp [h, hj])
  exact together Finset.univ a (by simp)

/-- Preserve satisfiability after any outside values are specified.
Only the set of exceptional coordinates is uniform in those values. -/
theorem preserve (hf : Width d f) (real : ∃ a, f a = true) :
    ∃ s : Finset I, s.card ≤ d ∧
      ∀ x : I → B, ∃ y, f y = true ∧ ∀ j ∉ s, y j = x j := by
  induction d generalizing f with
  | zero =>
    obtain ⟨a, ha⟩ := real
    exact ⟨∅, by simp, fun x => ⟨x, (zero_const hf x a).trans ha, by simp⟩⟩
  | succ k ih =>
    by_cases fixed : ∀ i a v, f (update a i v) = f a
    · obtain ⟨a, ha⟩ := real
      exact ⟨∅, by simp, fun x => ⟨x, (unchanged fixed x a).trans ha, by simp⟩⟩
    push_neg at fixed
    obtain ⟨i,a,v,ne⟩ := fixed
    have live : diff i v (a i) f a = true := by
      unfold diff
      rw [update_eq_self]
      revert ne
      cases f (update a i v) <;> cases f a <;> decide
    obtain ⟨s, small, works⟩ := ih (drop hf i v (a i)) ⟨a, live⟩
    refine ⟨insert i s, (Finset.card_insert_le _ _).trans (by omega), ?_⟩
    intro x
    obtain ⟨y, dy, agree⟩ := works x
    have one : ∃ w, f (update y i w) = true := by
      unfold diff at dy
      by_cases yes : f (update y i v) = true
      · exact ⟨v, yes⟩
      refine ⟨a i, ?_⟩
      simpa [Bool.eq_false_iff.mpr yes] using dy
    obtain ⟨w, hw⟩ := one
    refine ⟨update y i w, hw, ?_⟩
    intro j hj
    simp only [Finset.mem_insert, not_or] at hj
    rw [update_of_ne hj.1]
    exact agree j hj.2

end Finite

omit [DecidableEq I] in
theorem widen (hf : Width d f) (le : d ≤ e) : Width e f := by
  induction hf with
  | term s f hs sf => exact .term _ _ (hs.trans le) sf
  | add _ _ ih ik => exact .add ih ik

omit [DecidableEq I] in
theorem negate (hf : Width d f) : Width d (fun a => !(f a)) := by
  convert Width.add hf (constant d true) using 1
  funext a
  dsimp only
  cases f a <;> rfl

/-- One adaptive query followed by one of two continuations. -/
theorem branch {r : (I → B) → Bool} (hr : Width d r)
    (hf : Width e f) (hg : Width e g) :
    Width (d+e) (fun a => if r a then f a else g a) := by
  convert Width.add (product hr hf) (product (negate hr) hg) using 1
  funext a
  dsimp only
  cases r a <;> simp

def parity (fs : List ((I → B) → Bool)) (a : I → B) : Bool :=
  fs.foldr (fun fn x => fn a ^^ x) false

omit [DecidableEq I] in
theorem sum (fs : List ((I → B) → Bool)) (hs : ∀ fn ∈ fs, Width d fn) :
    Width d (parity fs) := by
  induction fs with
  | nil => exact constant d false
  | cons p ps ih =>
    exact .add (hs p (by simp)) (ih fun x hx => hs x (by simp [hx]))

theorem oneTriple {u v : (I → B) → Bool} (idx : I) (pred : B → Bool)
    (hu : Width d u) (hv : Width d v) (hf : Width d f) :
    Width (1+3*d) (fun a => pred (a idx) && u a && v a && f a) := by
  have h : Width 1 (fun a : I → B => pred (a idx)) := by
    refine Width.term {idx} _ (by simp) ?_
    intro a b h
    exact congrArg pred (h idx (by simp))
  rw [show 1+3*d = 1+d+d+d by omega]
  exact product (product (product h hu) hv) hf

#print axioms product
#print axioms branch
#print axioms sum
#print axioms oneTriple
#print axioms drop
#print axioms preserve
end Transcript
