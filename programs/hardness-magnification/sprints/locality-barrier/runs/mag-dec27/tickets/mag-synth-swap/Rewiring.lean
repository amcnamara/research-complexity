import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod

/- Rigidity under permuting the context and selector input names together.
   On a mixed pair flipping both bits is the same as exchanging them.
   At equal bits the factor forces the table to vanish. -/
namespace MaskedRewiring

variable {I : Type} [DecidableEq I]
abbrev Word (I : Type) := I → Bool
abbrev Table (I : Type) := Word I → Bool

def flip (p : I × I) (x : Word I) : Word I :=
  fun i => if i = p.1 ∨ i = p.2 then !x i else x i

def Factor (f : Table I) (p : I × I) : Prop :=
  (∀ x, f x = true → x p.1 ≠ x p.2) ∧ (∀ x, f (flip p x) = f x)

def Act (σ : I → I) (p : I × I) : I × I := (σ p.1, σ p.2)

lemma commute (p q : I × I) (x : Word I) :
    flip p (flip q x) = flip q (flip p x) := by
  funext i
  simp only [flip]
  split <;> split <;> rfl

lemma rename {f : Table I} {p : I × I} (hp : Factor f p)
    {σ : I → I} (hs : Function.Injective σ) :
    Factor (fun x => f (x ∘ σ)) (Act σ p) := by
  refine ⟨fun x hx => hp.1 (x ∘ σ) hx, fun x => ?_⟩
  have eq : flip (Act σ p) x ∘ σ = flip p (x ∘ σ) := by
    funext i
    simp [flip, Act, hs.eq_iff]
  exact (congrArg f eq).trans (hp.2 _)

/- Equality on 10 transports a disjoint factor in reverse. If a factor meets
   exactly one selector, the flip of the 10 witness has equal selector bits. -/
lemma liftFactor {f g : Table I} {p q : I × I}
    (hp : Factor f p)
    (live : ∃ w, w p.1 = true ∧ w p.2 = false ∧ f w = true)
    (off : ∀ x, x p.1 = true ∨ x p.2 = false → g x = f x)
    (hq : Factor g q) : Factor f q := by
  have nz : ∀ x, g x = true → x p.1 ≠ x p.2 := by
    intro x hx eq
    have valid : x p.1 = true ∨ x p.2 = false := by
      rw [eq]
      cases x p.2 <;> simp
    rw [off x valid] at hx
    exact hp.1 x hx eq
  obtain ⟨w, ha, hb, hw⟩ := live
  have witness : g (flip q w) = true := (hq.2 w).trans ((off w (.inl ha)).trans hw)
  have pair : (p.1 = q.1 ∨ p.1 = q.2) ↔ (p.2 = q.1 ∨ p.2 = q.2) := by
    have h := nz _ witness
    simp only [flip, ha, hb] at h
    by_cases h₁ : p.1 = q.1 ∨ p.1 = q.2 <;>
      by_cases h₂ : p.2 = q.1 ∨ p.2 = q.2 <;> simp_all only [h₁, h₂, if_true, if_false] <;> exact (h rfl).elim
  by_cases h₁ : p.1 = q.1 ∨ p.1 = q.2
  · have h₂ := pair.mp h₁
    have diff : p.1 ≠ p.2 := by
      intro h
      rw [h, hb] at ha
      contradiction
    have equiv : q = p ∨ q = p.swap := by
      rcases h₁ with e | e <;> rcases h₂ with d | d
      · exact (diff (e.trans d.symm)).elim
      · exact .inl (Prod.ext e.symm d.symm)
      · exact .inr (Prod.ext d.symm e.symm)
      · exact (diff (e.trans d.symm)).elim
    rcases equiv with rfl | rfl
    · exact hp
    · refine ⟨fun x hx => Ne.symm (hp.1 x hx), fun x => ?_⟩
      have he : flip p.swap x = flip p x := by
        funext i
        simp [flip, or_comm]
      rw [he, hp.2]
  have h₂ := mt pair.mpr h₁
  have ta : ∀ x, flip q x p.1 = x p.1 := fun x => if_neg h₁
  have tb : ∀ x, flip q x p.2 = x p.2 := fun x => if_neg h₂
  have ea : ∀ x, flip p x p.1 = !x p.1 := by intro x; simp [flip]
  have eb : ∀ x, flip p x p.2 = !x p.2 := by intro x; simp [flip]
  have valid : ∀ x, x p.1 = true ∨ x p.2 = false → f (flip q x) = f x := by
    intro x h
    have hv : flip q x p.1 = true ∨ flip q x p.2 = false := by rw [ta, tb]; exact h
    rw [← off _ hv, hq.2, off _ h]
  constructor
  · intro x hx
    by_cases h : x p.1 = true ∨ x p.2 = false
    · exact hq.1 x ((off x h).trans hx)
    have h' : flip p x p.1 = true ∨ flip p x p.2 = false := by
      rw [ea, eb]
      cases h₃ : x p.1 <;> simp_all
    have hh := hq.1 _ ((off _ h').trans ((hp.2 x).trans hx))
    simpa [flip, Ne.symm (not_or.mp h₁).1, Ne.symm (not_or.mp h₁).2,
      Ne.symm (not_or.mp h₂).1, Ne.symm (not_or.mp h₂).2] using hh
  · intro x
    by_cases h : x p.1 = true ∨ x p.2 = false
    · exact valid x h
    have h' : flip p x p.1 = true ∨ flip p x p.2 = false := by
      rw [ea, eb]
      cases h₃ : x p.1 <;> simp_all
    rw [← hp.2 (flip q x), commute, valid _ h', hp.2]

theorem rigidity [Fintype I] {f : Table I} {p : I × I}
    (hp : Factor f p)
    (live : ∃ w, w p.1 = true ∧ w p.2 = false ∧ f w = true)
    {σ : I → I} (hs : Function.Injective σ)
    (off : ∀ x, x p.1 = true ∨ x p.2 = false → f (x ∘ σ) = f x) :
    ∀ x, f (x ∘ σ) = f x := by
  let g : Table I := fun x => f (x ∘ σ)
  let S := {q // Factor f q}
  let act : S → S := fun q =>
    ⟨Act σ q.val, liftFactor (g := g) hp live off (rename q.property hs)⟩
  have hi : Function.Injective act := by
    intro r t h
    have h' : Act σ r.val = Act σ t.val := congrArg Subtype.val h
    exact Subtype.ext (Prod.ext (hs (congrArg Prod.fst h')) (hs (congrArg Prod.snd h')))
  obtain ⟨q,hq⟩ := Finite.surjective_of_injective hi ⟨p,hp⟩
  have e : Act σ q.val = p := congrArg Subtype.val hq
  have hf : Factor g p := e ▸ rename q.property hs
  intro x
  by_cases h : x p.1 = true ∨ x p.2 = false
  · exact off x h
  have hx : flip p x p.1 = true := by
    simp [flip]
    cases h₁ : x p.1 <;> simp_all
  change g x = f x
  exact (hf.2 x).symm.trans ((off _ (.inl hx)).trans (hp.2 x))

#print axioms rigidity
end MaskedRewiring
