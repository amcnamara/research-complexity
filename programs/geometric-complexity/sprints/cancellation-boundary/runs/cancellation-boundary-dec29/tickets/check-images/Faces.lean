import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/- Entire maximizing faces. The map need not be injective. Lists are in
   chronological order. No perturbation or choice among ties is used. -/
namespace ImageCheck
variable {E F : Type} [AddCommGroup E] [Module ℝ E] [AddCommGroup F] [Module ℝ F]
abbrev Score (E : Type) [AddCommGroup E] [Module ℝ E] := E →ₗ[ℝ] ℝ

def face (w : Score E) (X : Set E) := {x ∈ X | ∀ y ∈ X, w y ≤ w x}

def run : List (Score E) → Set E → Set E
  | [], X => X
  | w :: ws, X => run ws (face w X)

theorem pull (A : E →ₗ[ℝ] F) (w : Score F) (X : Set E) :
    face w (A '' X) = A '' face (w.comp A) X := by
  ext y
  constructor
  · rintro ⟨⟨x,hx,rfl⟩,best⟩
    exact ⟨x,⟨hx,fun z hz => best (A z) ⟨z,hz,rfl⟩⟩,rfl⟩
  · rintro ⟨x,⟨hx,best⟩,rfl⟩
    refine ⟨⟨x,hx,rfl⟩,?_⟩
    rintro _ ⟨z,hz,rfl⟩
    exact best z hz

theorem pullList (A : E →ₗ[ℝ] F) (ws : List (Score F)) (X : Set E) :
    run ws (A '' X) = A '' run (ws.map (fun w => w.comp A)) X := by
  induction ws generalizing X with
  | nil => rfl
  | cons w ws ih => rw [run, pull, ih, List.map_cons, run]

def base (R P : Set E) := {x | ∃ r ∈ R, ∃ p ∈ P, x = r + p}

theorem intact (w : Score E) (R P : Set E) (flat : ∀ p ∈ P, w p = 0) :
    face w (base R P) = base (face w R) P := by
  ext x
  constructor
  · rintro ⟨⟨r,hr,p,hp,rfl⟩,best⟩
    refine ⟨r,⟨hr,?_⟩,p,hp,rfl⟩
    intro s hs
    simpa only [map_add, flat p hp, add_zero] using
      best (s+p) ⟨s,hs,p,hp,rfl⟩
  · rintro ⟨r,⟨hr,best⟩,p,hp,rfl⟩
    refine ⟨⟨r,hr,p,hp,rfl⟩,?_⟩
    rintro _ ⟨s,hs,q,hq,rfl⟩
    simpa only [map_add, flat p hp, flat q hq, add_zero] using best s hs

theorem intactList (ws : List (Score E)) (R P : Set E)
    (flat : ∀ w ∈ ws, ∀ p ∈ P, w p = 0) :
    run ws (base R P) = base (run ws R) P := by
  induction ws generalizing R with
  | nil => rfl
  | cons w ws ih =>
    rw [run, intact w _ _ (flat w (by simp)), ih, run]
    exact fun u hu => flat u (List.mem_cons_of_mem _ hu)

def pyramid (B : Set E) (e : E) : Set E :=
  {z | ∃ b ∈ B, ∃ t : ℝ, 0 ≤ t ∧ t ≤ 1 ∧ z = t • b + (1-t) • e}

theorem removeApex (w : Score E) (B : Set E) (e : E)
    (lower : ∃ b ∈ B, w e < w b) :
    face w (pyramid B e) = face w B := by
  have sub : B ⊆ pyramid B e := fun b hb => ⟨b,hb,1,zero_le_one,le_rfl,by simp⟩
  obtain ⟨a,ha,gt⟩ := lower
  ext x
  constructor
  · rintro ⟨⟨b,hb,t,ht,top,rfl⟩,best⟩
    have above := gt.trans_le (best a (sub ha))
    have cmp := best b (sub hb)
    have one : t = 1 := by
      by_contra ne
      have h := mul_pos (sub_pos.mpr (lt_of_le_of_ne top ne)) (sub_pos.mpr above)
      have k := mul_le_mul_of_nonneg_left cmp ht
      have val : w (t • b + (1-t) • e) = t*w b + (1-t)*w e := by
        simp only [map_add, map_smul, smul_eq_mul]
      linarith only [h,k,val]
    exact ⟨by simpa [one] using hb,fun y hy => best y (sub hy)⟩
  · rintro ⟨hx,best⟩
    refine ⟨sub hx,?_⟩
    rintro _ ⟨b,hb,t,ht,top,rfl⟩
    simp only [map_add, map_smul, smul_eq_mul]
    have he := gt.trans_le (best a ha)
    linarith only [mul_le_mul_of_nonneg_left (best b hb) ht,
      mul_le_mul_of_nonneg_left he.le (sub_nonneg.mpr top)]

/-- Even a nonzero score in a later space can pull back to zero.
    The first effective score removes the apex, after which the whole
    designated factor P survives every remaining restriction. -/
theorem survival (ws : List (Score E)) (R P : Set E) (e : E)
    (flat : ∀ w ∈ ws, ∀ p ∈ P, w p = 0)
    (beats : ∀ w ∈ ws, w ≠ 0 → ∃ b ∈ base R P, w e < w b) :
    ((∀ w ∈ ws, w = 0) ∧ run ws (pyramid (base R P) e) = pyramid (base R P) e) ∨
    run ws (pyramid (base R P) e) = base (run ws R) P := by
  induction ws with
  | nil => exact .inl ⟨by simp,rfl⟩
  | cons w ws ih =>
    by_cases zero : w = 0
    · subst w
      have trivialFace (X : Set E) : face 0 X = X := by ext; simp [face]
      rw [run, trivialFace, run, trivialFace]
      rcases ih (fun u hu => flat u (List.mem_cons_of_mem _ hu))
          (fun u hu => beats u (List.mem_cons_of_mem _ hu)) with h | h
      · exact .inl ⟨by simpa using h.1,h.2⟩
      · exact .inr h
    · right
      have keep := intactList (w :: ws) R P flat
      rw [run, removeApex _ _ _ (beats w (by simp) zero)]
      exact keep

#print axioms pullList
#print axioms removeApex
#print axioms survival
end ImageCheck
