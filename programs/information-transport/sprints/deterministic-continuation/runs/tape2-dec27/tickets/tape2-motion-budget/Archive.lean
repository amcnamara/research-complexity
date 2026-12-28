import Std

/- Greedy deletions of conflicting blocks. A pair can lie entirely
   inside one block. No assumption on the order of greedy choices. -/
namespace BlockArchive

variable {X Y : Type}

def touches (block : X → Nat) (edge : X × X) (b : Nat) :=
  block edge.1 = b ∨ block edge.2 = b

def separate (block : X → Nat) (edge other : X × X) :=
  ∀ b, touches block edge b → ¬ touches block other b

def conflict (proj : X → Y) (bit : X → Bool) (e : X × X) :=
  proj e.1 = proj e.2 ∧ bit e.1 ≠ bit e.2

theorem hits (proj : X → Y) (bit : X → Bool) (block : X → Nat)
    (bad : List Nat) (model : Y → Bool)
    (ok : ∀ x, block x ∉ bad → bit x = model (proj x))
    (e : X × X) (clash : conflict proj bit e) :
    ∃ b ∈ bad, touches block e b := by
  by_cases a : block e.1 ∈ bad
  · exact ⟨_, a, Or.inl rfl⟩
  by_cases b : block e.2 ∈ bad
  · exact ⟨_, b, Or.inr rfl⟩
  exact (clash.2 (by rw [ok _ a, ok _ b, clash.1])).elim

theorem count (block : X → Nat) (bad : List Nat) (pairs : List (X × X))
    (disjoint : pairs.Pairwise (separate block))
    (met : ∀ e ∈ pairs, ∃ b ∈ bad, touches block e b) :
    pairs.length ≤ bad.length := by
  induction pairs generalizing bad with
  | nil => simp
  | cons e es ih =>
    obtain ⟨rest, sep⟩ := List.pairwise_cons.mp disjoint
    obtain ⟨b, mem, touch⟩ := met e (by simp)
    have h : es.length ≤ (bad.erase b).length := by
      apply ih _ sep
      intro f hf
      obtain ⟨c, hc, hit⟩ := met f (List.mem_cons_of_mem _ hf)
      have ne : c ≠ b := by
        intro eq
        exact rest f hf b touch (eq ▸ hit)
      exact ⟨c, (List.mem_erase_of_ne ne).mpr hc, hit⟩
    have lower : 0 < bad.length := List.length_pos_of_mem mem
    rw [List.length_erase_of_mem mem] at h
    rw [List.length_cons]
    omega

/-- Every greedy list for a true candidate fits, even on a prefix. -/
theorem survives (proj : X → Y) (bit : X → Bool) (block : X → Nat)
    (bad : List Nat) (r : Nat) (budget : bad.length ≤ r)
    (model : Y → Bool) (ok : ∀ x, block x ∉ bad → bit x = model (proj x))
    (pairs : List (X × X)) (disjoint : pairs.Pairwise (separate block))
    (clash : ∀ e ∈ pairs, conflict proj bit e) : pairs.length ≤ r :=
  Nat.le_trans (count block bad pairs disjoint
    (fun e mem => hits proj bit block bad model ok e (clash e mem))) budget

/-- The implicit prefix can be used as an exact source under a new model.
    Use the Boolean answer to an existence query for each new coordinate.
    The implementation of those queries is a separate issue. -/
noncomputable def predict (src : X → Bool) (drop : X → Bool)
    (proj : X → Y) (y : Y) : Bool := by
  classical
  exact decide (∃ x, drop x = false ∧ proj x = y ∧ src x = true)

noncomputable def rebuild (src : X → Bool) (drop : X → Bool)
    (proj : X → Y) (x : X) :=
  if drop x then src x else predict src drop proj (proj x)

theorem recover (actual src : X → Bool) (drop : X → Bool) (proj : X → Y)
    (old : ∀ x, src x = actual x)
    (clear : ∀ x y, drop x = false → drop y = false →
      ¬ conflict proj src (x,y)) :
    ∀ x, rebuild src drop proj x = actual x := by
  classical
  intro x
  rw [← old x]
  cases hx : drop x with
  | true => simp [rebuild, hx]
  | false =>
    simp only [rebuild, hx, Bool.false_eq_true, if_false, predict]
    cases bx : src x with
    | true =>
      exact decide_eq_true ⟨x, hx, rfl, bx⟩
    | false =>
      apply decide_eq_false
      rintro ⟨y, hy, eq, byy⟩
      exact clear y x hy hx ⟨eq, by simp [byy, bx]⟩

#print axioms survives
#print axioms recover
end BlockArchive
