import Mathlib

/- The prefix has four triangular groups of equations. After cancelling
   equal terms in characteristic two, they have the following form.
   The tail and payload coefficients are also forced. -/
namespace TimedRequest

variable {A X B S Y : Type*} [AddCommGroup X] [AddCommGroup S]

-- G₁,G₂ are the two column blocks. Ux and Dz include the switches.
def Prefix (G₁ : A → X) (G₂ : S → X) (E : A → B)
    (Dz : B → S) (cut : S → S) (c a : A) (b : B) (s : S) (x : X) : Prop :=
  a = c ∧ b = E a ∧ s = cut (Dz b) ∧ x = G₁ a + G₂ s

def Completion (G₁ : A → X) (G₂ : S → X) (E : A → B)
    (Dz : B → S) (cut : S → S) (Ux : X → Y) (u : Y → ZMod 2) (c : A) : Prop :=
  ∃ (a : A) (b : B) (s : S) (x : X) (tail : S) (y : Y),
    Prefix G₁ G₂ E Dz cut c a b s x ∧ tail = Dz b - s ∧ y = Ux x ∧ u y = 0

theorem forced (G₁ : A → X) (G₂ : S → X) (E : A → B)
    (Dz : B → S) (cut : S → S) (Ux : X → Y) (u : Y → ZMod 2) (c : A) :
    Completion G₁ G₂ E Dz cut Ux u c ↔
      u (Ux (G₁ c + G₂ (cut (Dz (E c))))) = 0 := by
  constructor
  · rintro ⟨a, b, s, x, t, y, ⟨rfl, rfl, rfl, rfl⟩, _, rfl, hit⟩
    exact hit
  · intro hit
    exact ⟨c, E c, cut (Dz (E c)), _, Dz (E c) - cut (Dz (E c)), _,
      ⟨rfl, rfl, rfl, rfl⟩, rfl, rfl, hit⟩

/-- A changed last coefficient separates the graph label from *every*
    earlier time and name, including requests from another basis. -/
theorem fresh {d : ℕ} (Z : (Fin d → ZMod 2) → (Fin d → ZMod 2))
    (c c' : Fin d → ZMod 2) (i j : Fin d) (h : j < i) (nz : Z c i ≠ 0) :
    (c, (fun l => if l ≤ i then Z c l else 0)) ≠
    (c', (fun l => if l ≤ j then Z c' l else 0)) := by
  intro eq
  have e := congrFun (congrArg Prod.snd eq) i
  simp [not_le.mpr h, nz] at e

theorem complement {M g δ e : ℕ} (pos : 1 ≤ g)
    (delta : δ < g) (small : g ≤ M) (bit : e ≤ 1) :
    2*M - (M-g+1+δ) = M+g-1-δ ∧ M ≤ M + g - 1 - δ ∧ M + g - 1 - δ < M + g ∧
    (M + g - 1 - δ + (4*g + δ) + e) - (M + 2*g) = 3*g - 1 + e ∧
    g ≤ 3*g - 1 + e ∧ 3*g - 1 + e ≤ 7*g := by
  omega

#print axioms forced
#print axioms fresh
#print axioms complement
end TimedRequest
