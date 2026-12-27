import ChargeSplit

/-!
A second proof of the charged linear threshold lemma via a backwards list
of signed observations. Overlap in a used wire saves a slot. At equality
there is no room for any such overlap or for a second sign on a variable.
-/
open ChargeSplit
namespace LinearInner

variable {n : Nat} {P : Env n} {f : Wire n} {b q c : Nat}

abbrev Lit (n : Nat) := Wire n × Bool

def Jump (f : Wire n) (i : Fin n) (d : Bool) :=
  ∃ x y, (∀ j, j ≠ i → x j = y j) ∧ x i = d ∧ f x = true ∧ f y = false

def Essential (f : Wire n) := ∀ i, ∃ d, Jump f i d

def Unate (f : Wire n) := ∀ i, ¬ (Jump f i true ∧ Jump f i false)

/-- The selected observations suffice to witness every ordered separation.
The sign is required only if we fill every slot. -/
def Cover (P : Env n) (f : Wire n) (b : Nat) :=
  ∃ L : List (Lit n), (∀ u ∈ L, P u.1) ∧ L.length ≤ b+1 ∧
    ∀ x y, f x = true → f y = false →
      ∃ u ∈ L, u.1 x ≠ u.1 y ∧ (L.length = b+1 → u.1 x = u.2)

private theorem separate (v : Wire n) (L : List (Lit n)) :
    ∃ (A : List (Lit n)) (B : List Bool), A.length + B.length = L.length ∧
      (∀ u ∈ A, u.1 ≠ v) ∧
      ∀ u, u ∈ L ↔ u ∈ A ∨ (u.1 = v ∧ u.2 ∈ B) := by
  induction L with
  | nil => exact ⟨[], [], rfl, by simp, by simp⟩
  | cons u L ih =>
    obtain ⟨A, B, len, avoid, mem⟩ := ih
    obtain ⟨w, d⟩ := u
    by_cases e : w = v
    · subst w
      refine ⟨A, d :: B, by simp [← Nat.add_assoc, len], avoid, ?_⟩
      intro t
      simp only [List.mem_cons, mem t, Prod.ext_iff]
      rw [and_or_left, or_left_comm]
    · refine ⟨(w, d) :: A, B, by simp only [List.length_cons]; omega, ?_, ?_⟩
      · intro u hu
        rcases List.mem_cons.mp hu with rfl | h
        · exact e
        · exact avoid u h
      · intro t
        simp only [List.mem_cons, mem t, or_assoc]

private theorem pull (v : Wire n) (k : Nat) (args : Bool → List (Lit n))
    (len : ∀ d, (args d).length ≤ k+1)
    (avail : ∀ d, ∀ u ∈ args d, P u.1)
    (witness : ∀ d x y, v x ≠ v y →
        ∃ u ∈ args d, u.1 x ≠ u.1 y ∧ (v x = d → u.1 x = u.2))
    (after : Cover (extend P v) f b) : Cover P f (b+k) := by
  obtain ⟨L, valid, bound, cover⟩ := after
  obtain ⟨A, B, size, avoid, mem⟩ := separate v L
  have old : ∀ u ∈ A, P u.1 := fun u hu =>
    (valid u ((mem u).mpr (.inl hu))).resolve_right (avoid u hu)
  cases B with
  | nil =>
    simp only [List.length_nil] at size
    refine ⟨A, old, by omega, ?_⟩
    intro x y hx hy
    obtain ⟨u, hu, delta, sign⟩ := cover x y hx hy
    have h := (mem u).mp hu
    simp at h
    exact ⟨u, h, delta, fun _ => sign (by omega)⟩
  | cons d ds =>
    rw [List.length_cons] at size
    have ar := len d
    have full : (A ++ args d).length = b+k+1 → L.length = b+1 ∧ ds = [] := by
      rw [List.length_append]
      intro eq
      exact ⟨by omega, List.eq_nil_of_length_eq_zero (by omega)⟩
    refine ⟨A ++ args d, ?_, by rw [List.length_append]; omega, ?_⟩
    · intro u hu
      exact (List.mem_append.mp hu).elim (old u) (avail d u)
    intro x y hx hy
    obtain ⟨u, hu, delta, sign⟩ := cover x y hx hy
    rcases (mem u).mp hu with h | ⟨e, bit⟩
    · exact ⟨u, List.mem_append.mpr (.inl h), delta, fun sat => sign (full sat).1⟩
    rw [e] at sign delta
    obtain ⟨a, ha, diff, chosen⟩ := witness d x y delta
    refine ⟨a, List.mem_append.mpr (.inr ha), diff, ?_⟩
    intro sat
    obtain ⟨eq, endList⟩ := full sat
    subst ds
    exact chosen ((sign eq).trans (List.mem_singleton.mp bit))

private theorem booleanStep (a d x y z w : Bool) (diff : pairOp a x y ≠ pairOp a z w) :
    (x ≠ z ∧ (pairOp a x y = d → x = d)) ∨
    (y ≠ w ∧ (pairOp a x y = d → y = d)) := by
  revert diff
  cases a <;> cases d <;> cases x <;> cases y <;> cases z <;> cases w <;> decide

theorem backward (dag : DM P f b q c) : Cover P f b := by
  induction dag with
  | @out P f h =>
    refine ⟨[(f, true)], by simpa, by simp, ?_⟩
    intro x y hx hy
    exact ⟨(f, true), by simp, by simp [hx, hy]⟩
  | const v _ ih =>
    exact pull (fun _ => v) 0 (fun _ => []) (by simp) (by simp)
      (fun _ _ _ diff => (diff rfl).elim) ih
  | @neg P f b q c g hg _ ih =>
    refine pull (fun x => !(g x)) 0 (fun d => [(g, !d)]) (by simp) (by simp [hg]) ?_ ih
    intro d x y diff
    refine ⟨(g, !d), by simp, fun e => diff (congrArg Bool.not e), ?_⟩
    intro e
    simp [← e]
  | @pair P f b q c g h a hg hh _ ih =>
    refine pull (fun x => pairOp a (g x) (h x)) 1 (fun d => [(g, d), (h, d)])
      (by simp) (by simp [hg, hh]) ?_ ih
    intro d x y diff
    rcases booleanStep a d _ _ _ _ diff with left | right
    · exact ⟨(g, d), by simp, left⟩
    · exact ⟨(h, d), by simp, right⟩

#print axioms backward

private theorem indexCount {α : Type} (idx : α → Nat) (L : List α) (k : Nat)
    (all : ∀ i < k, ∃ a ∈ L, idx a = i) : k ≤ L.length := by
  classical
  induction k generalizing L with
  | zero => simp
  | succ k ih =>
    obtain ⟨a, ha, ea⟩ := all k (Nat.lt_succ_self _)
    have rest : k ≤ (L.erase a).length := by
      apply ih
      intro i hi
      obtain ⟨b, hb, eb⟩ := all i (by omega)
      have ne : b ≠ a := fun e => (Nat.ne_of_lt hi) (eb.symm.trans ((congrArg idx e).trans ea))
      exact ⟨b, (List.mem_erase_of_ne ne).mpr hb, eb⟩
    rw [List.length_erase_of_mem ha] at rest
    have := List.length_pos_of_mem ha
    omega

private noncomputable def index (u : Lit n) : Nat := by
  classical
  exact if h : raw u.1 then (Classical.choose h).val else n

private theorem saturated (cov : Cover raw f b) (ess : Essential f) (bound : b+1 ≤ n) :
    Unate f := by
  classical
  obtain ⟨L, valid, width, witness⟩ := cov
  have hit (i : Fin n) (d : Bool) (h : Jump f i d) :
      ∃ u ∈ L, index u = i.val ∧ (L.length = b+1 → u.2 = d) := by
    obtain ⟨x, y, eq, bit, hx, hy⟩ := h
    obtain ⟨u, hu, diff, sgn⟩ := witness x y hx hy
    have a := valid u hu
    let j : Fin n := Classical.choose a
    have e : u.1 = fun z => z j := Classical.choose_spec a
    rw [e] at diff sgn
    have ji : j = i := Classical.byContradiction (fun ne => diff (eq _ ne))
    exact ⟨u, hu, by simp [index, a, show Classical.choose a = i from ji],
      fun sat => (sgn sat).symm.trans (ji.symm ▸ bit)⟩
  have all : ∀ i < n, ∃ a ∈ L, index a = i := by
    intro i hi
    obtain ⟨d, h⟩ := ess ⟨i, hi⟩
    obtain ⟨u, hu, eq, _⟩ := hit _ _ h
    exact ⟨u, hu, eq⟩
  have lower := indexCount index L n all
  have sat : L.length = b+1 := by omega
  intro i pair
  obtain ⟨a, ha, ea, sa⟩ := hit _ _ pair.1
  obtain ⟨b', hb, eb, sb⟩ := hit _ _ pair.2
  have ne : b' ≠ a := by
    intro bad
    have abs := (sb sat).symm.trans ((congrArg Prod.snd bad).trans (sa sat))
    contradiction
  have extra : n ≤ (L.erase a).length := by
    apply indexCount index
    intro j hj
    by_cases e : i.val = j
    · exact ⟨b', (List.mem_erase_of_ne ne).mpr hb, eb.trans e⟩
    obtain ⟨t, ht, et⟩ := all j hj
    have ht' : t ≠ a := fun u => e (ea.symm.trans ((congrArg index u.symm).trans et))
    exact ⟨t, (List.mem_erase_of_ne ht').mpr ht, et⟩
  rw [List.length_erase_of_mem ha] at extra
  have := List.length_pos_of_mem ha
  omega

/-- All essential variables in a charged n-gate circuit have a unique
direction of influence. A NOT either uses the last slot or forces more
than n gates. If there are no NOTs monotonicity alone suffices. -/
theorem budget (dag : DM raw f b q c) (cost : b + q + c ≤ n) (ess : Essential f) :
    Unate f := by
  by_cases h : q = 0
  · subst q
    obtain ⟨r, cap, up⟩ := rank dag
    intro i pair
    obtain ⟨x, y, eq, bit, hx, hy⟩ := pair.2
    have inc : Rising raw x y := by
      rintro _ ⟨j, rfl⟩ hx'
      by_cases e : j = i
      · subst j
        exact (Bool.false_ne_true (bit.symm.trans hx')).elim
      exact (eq j e).symm.trans hx'
    have rx := cap x
    have ry := cap y
    simp at rx ry
    exact Bool.false_ne_true (hy.symm.trans ((up x y inc).2 (by omega) hx))
  exact saturated (backward dag) ess (by omega)

#print axioms budget
end LinearInner
