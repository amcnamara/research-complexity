import Std

/- Semantic core of the bounded order test. J indexes the potential tuples,
   D j their positions, and I the variable names.  In the application they
   are finite. The proof allows repeated names and arbitrary Boolean tables. -/
namespace BoundedGuard

variable {I J V : Type} {D : J → Type}
variable (slot : (j : J) → D j → I) (ok : (j : J) → (D j → Bool) → Prop)
variable (marked : J → Bool)

def MapsTo : Prop :=
  ∃ f : I → Bool, ∀ j, marked j = true → ok j (fun a => f (slot j a))

def endpoint (s t : V) : Bool → V
  | false => s
  | true => t

/-- Existential variables over vertices. Each marked position in the
    description activates a disjunction of local equality patterns. -/
def Clauses (s t : V) : Prop :=
  ∃ x : I → V, (∀ i, x i = s ∨ x i = t) ∧
    ∀ j, marked j = true →
      ∃ b : D j → Bool, ok j b ∧ ∀ a, x (slot j a) = endpoint s t (b a)

theorem clauses_iff (s t : V) (hne : s ≠ t) :
    Clauses slot ok marked s t ↔ MapsTo slot ok marked := by
  constructor
  · intro h
    obtain ⟨x, hx, hg⟩ := h
    classical
    let f := fun i => decide (x i = t)
    have hf (i) : x i = endpoint s t (f i) := by
      rcases hx i with hi | hi <;> simp [f, hi, hne, endpoint]
    have inj (a b : Bool) (h : endpoint s t a = endpoint s t b) : a = b := by
      cases a <;> cases b <;> simp_all only [endpoint, hne, Ne.symm hne]
    refine ⟨f, ?_⟩
    intro j hj
    obtain ⟨b, hb, hmatch⟩ := hg j hj
    have eq : (fun a => f (slot j a)) = b :=
      funext fun a => inj _ _ ((hf _).symm.trans (hmatch a))
    rw [eq]
    exact hb
  · rintro ⟨f, hf⟩
    refine ⟨fun i => endpoint s t (f i), ?_, ?_⟩
    · intro i
      cases hi : f i <;> simp [hi, endpoint]
    · intro j hj
      exact ⟨fun a => f (slot j a), hf j hj, fun _ => rfl⟩

abbrev Edges (k : Nat) := Fin k → Fin k → Prop
abbrev Rank (k : Nat) := Fin k → Nat

/-- Distinct ranks induce a linear order. -/
def Distinct {k} (r : Rank k) := ∀ i j, r i = r j → i = j

def Path {k} (E : Edges k) : Prop :=
  ∃ p : Fin k → Fin k, (∀ v, ∃ i, p i = v) ∧
    (∀ i j, p i = p j → i = j) ∧
    ∀ i j, E (p i) (p j) ↔ i.val + 1 = j.val

def Holds (d : Nat) {k} (E : Edges k) (rank : Rank k) : Prop :=
  k = d ∧ Path E ∧ ∃ s t, (∀ v, ¬ E v s) ∧ E s t ∧ rank s < rank t ∧
    Clauses slot ok marked s t

/-- Put the accepting order first. Both orders see the same relation. -/
def Disagree (d n : Nat) : Prop :=
  ∃ k, k ≤ n ∧ ∃ (E : Edges k) (r r' : Rank k),
    Distinct r ∧ Distinct r' ∧ Holds slot ok marked d E r ∧
    ¬ Holds slot ok marked d E r'

def swap {k} (i : Fin k) : Nat :=
  if i.val = 0 then 1 else if i.val = 1 then 0 else i.val

theorem swap_distinct {k} : Distinct (@swap k) := by
  intro i j h
  apply Fin.ext
  unfold swap at h
  repeat' first | split at h | omega

theorem first_failure {d n : Nat} (hd : 2 ≤ d) :
    Disagree slot ok marked d n ↔ d ≤ n ∧ MapsTo slot ok marked := by
  constructor
  · rintro ⟨k, hkn, E, r, r', _, _, ⟨he, _, s, t, _, _, hlt, hc⟩, _⟩
    have hne : s ≠ t := fun h => (Nat.ne_of_lt hlt) (congrArg r h)
    exact ⟨he ▸ hkn, (clauses_iff slot ok marked s t hne).mp hc⟩
  · rintro ⟨hdn, hm⟩
    let E : Edges d := fun i j => i.val + 1 = j.val
    let s : Fin d := ⟨0, by omega⟩
    let t : Fin d := ⟨1, by omega⟩
    have hp : Path E :=
      ⟨id, fun v => ⟨v, rfl⟩, fun _ _ he => he, fun _ _ => Iff.rfl⟩
    refine ⟨d, hdn, E, Fin.val, swap, fun _ _ h => Fin.ext h, swap_distinct,
      ⟨rfl, hp, s, t, ?_, rfl, Nat.zero_lt_one, ?_⟩, ?_⟩
    · intro v
      exact Nat.succ_ne_zero _
    · exact (clauses_iff slot ok marked s t (by simp [s, t])).mpr hm
    · rintro ⟨_, _, a, b, ha, hab, hlt, _⟩
      have az : a.val = 0 := by
        by_cases h : a.val = 0
        · exact h
        · apply False.elim
          apply ha ⟨a.val - 1, by omega⟩
          change a.val - 1 + 1 = a.val
          omega
      change a.val + 1 = b.val at hab
      have bo : b.val = 1 := by omega
      simp [swap, az, bo] at hlt

#print axioms clauses_iff
#print axioms first_failure

end BoundedGuard
