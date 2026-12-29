import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.FinCases

/- The shared vector of guarded ordinary signals is an arbitrary
   Boolean map. Each observed output may also see one raw variable,
   provided one value of that variable forces a constant output. -/
namespace Monitored
variable {k g : ℕ}
abbrev Vars (k : ℕ) := Fin k → Fin 3 → Bool
abbrev Tap (k : ℕ) := Option (Fin k × Fin 3)

def triple (x : Vars k) (i : Fin k) : Bool := x i 0 && x i 1 && x i 2

def read (x : Vars k) : Tap k → Bool
  | none => false
  | some (j,d) => x j d

def vary (tap : Fin k → Tap k) (u : Fin k → Bool) : Vars k :=
  fun i d => if tap i = some (i,d) then true else u i

theorem vary_triple (tap : Fin k → Tap k) (u : Fin k → Bool) (i : Fin k) :
    triple (vary tap u) i = u i := by
  unfold triple vary
  cases h : tap i with
  | none => simp
  | some z =>
    obtain ⟨j,d⟩ := z
    fin_cases d <;> by_cases e : j = i <;> simp [e]

theorem guard_count (tap : Fin k → Tap k)
    (shared : Vars k → Fin g → Bool)
    (out : Fin k → (Fin g → Bool) → Bool → Bool)
    (correct : ∀ x i, out i (shared x) (read x (tap i)) = triple x i)
    (forcing : ∀ i j d, tap i = some (j,d) → ∃ b c, ∀ y, out i y b = c) :
    k ≤ g := by
  have own : ∀ i j d, tap i = some (j,d) → j = i := by
    intro i j d h
    by_contra ne
    obtain ⟨b, c, hc⟩ := forcing i j d h
    have ha := correct (fun r _ => if r = i then true else b) i
    have hb := correct (fun r _ => if r = i then false else b) i
    simp [triple, h, read, ne, hc] at ha hb
    simp_all
  have fixed (u v : Fin k → Bool) (i : Fin k) :
      read (vary tap u) (tap i) = read (vary tap v) (tap i) := by
    cases h : tap i with
    | none => rfl
    | some z =>
      obtain ⟨j,d⟩ := z
      have e := own i j d h
      subst j
      simp [read, vary, h]
  have inj : Function.Injective (fun u => shared (vary tap u)) := by
    intro u v h
    funext i
    change shared (vary tap u) = shared (vary tap v) at h
    rw [← vary_triple tap u i, ← vary_triple tap v i,
        ← correct, ← correct, h, fixed u v i]
  have bound := Fintype.card_le_of_injective _ inj
  simp only [Fintype.card_fun, Fintype.card_bool, Fintype.card_fin] at bound
  exact (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp bound

#print axioms guard_count
end Monitored
