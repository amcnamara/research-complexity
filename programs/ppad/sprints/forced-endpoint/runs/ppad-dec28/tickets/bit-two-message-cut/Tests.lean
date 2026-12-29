import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Finset.Card

/- The replier may choose one anchor per test. Input words in a fixed
   first-message class need not be the same away from the chosen bits. -/
namespace Tests

def s (x : Bool × Bool) : Bool × Bool := (x.1 && !x.2, false)
def p (B : Bool) (y : Bool × Bool) := (B, y.1)

theorem guard (B : Bool) (x y : Bool × Bool) :
    s x = y ∧ p B y = x ↔ B = false ∧ x = (false,false) ∧ y = (false,false) := by
  rcases x with ⟨u,v⟩
  rcases y with ⟨w,z⟩
  cases B <;> cases u <;> cases v <;> cases w <;> cases z <;> decide

variable {A B T H W J : Type}

def passes (val : W → J → Bool) (test : T → J)
    (anchor : T → H → J) (w : W) (f : T → H) :=
  ∀ t, val w (test t) = val w (anchor t (f t))

/-- All tests use a common fixed index and prefix. Each test has a list
    of anchors in its own group. Overlap between lists is allowed. -/
theorem adaptive_injective
    (val : W → J → Bool) (test : T → J) (anchor : T → H → J)
    (send : W → A) (a : A) (reply : A → (T → H) → B) (out : W → B → Bool)
    (distinct : ∀ t, Function.Injective (anchor t))
    (shatter : ∀ (v : J → Bool) (u : T → Bool), ∃ w,
      send w = a ∧ (∀ t h, val w (anchor t h) = v (anchor t h)) ∧
      (∀ t, val w (test t) = u t))
    (correct : ∀ w, send w = a → ∀ f,
      out w (reply (send w) f) = true ↔ passes val test anchor w f) :
    Function.Injective (reply a) := by
  classical
  intro f g e
  funext i
  by_contra ne
  let v := fun j => decide (j = anchor i (f i))
  obtain ⟨w,hw,ha,ht⟩ := shatter v (fun t => v (anchor t (f t)))
  have pass : passes val test anchor w f := fun t => (ht t).trans (ha t _).symm
  have h := (correct w hw f).mpr pass
  rw [hw, e, ← hw] at h
  have fail := (correct w hw g).mp h i
  rw [ht, ha] at fail
  have diff := (distinct i).ne (Ne.symm ne)
  simp [v,diff] at fail

theorem price [Fintype T] [Fintype H] [Fintype B] (f : (T → H) → B)
    (inj : Function.Injective f) :
    Fintype.card H ^ Fintype.card T ≤ Fintype.card B := by
  classical
  simpa [Fintype.card_fun] using Fintype.card_le_of_injective f inj

#print axioms guard
#print axioms adaptive_injective
#print axioms price

end Tests
