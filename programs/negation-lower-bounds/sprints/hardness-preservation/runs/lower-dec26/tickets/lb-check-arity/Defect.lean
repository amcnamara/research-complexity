import Std

/- Independent check of the exceptional set for one adaptive probe.
   Use the original shores as the counting lists. A set of actual
   deletions Y may depend on the defect, inside a common envelope Z.
   No minimum deficient subset or union over matchings is required. -/
namespace ArityCheck

open Classical
variable {P H : Type}

noncomputable def one (q : Prop) : Nat := if q then 1 else 0

noncomputable def count {A : Type} (l : List A) (s : A → Prop) : Nat :=
  (l.map fun a => one (s a)).sum

def join (s t : P → Prop) (p : P) : Prop := s p ∨ t p
def meet (s t : P → Prop) (p : P) : Prop := s p ∧ t p

private theorem zeros {A : Type} (l : List A) : (l.map fun _ => 0 : List Nat).sum = 0 := by
  induction l with
  | nil => rfl
  | cons _ _ ih => simp [ih]

private theorem balance (l : List P) (s t : P → Prop) :
    count l (join s t) + count l (meet s t) = count l s + count l t := by
  induction l with
  | nil => simp [count]
  | cons p ps ih =>
    have h : one (join s t p) + one (meet s t p) = one (s p) + one (t p) := by
      by_cases hs : s p <;> by_cases ht : t p <;> simp [join, meet, one, hs, ht]
    simp only [count, List.map_cons, List.sum_cons] at ih ⊢
    omega

def live (adj : P → H → Prop) (z : H → Prop) (s : P → Prop) (h : H) : Prop :=
  ¬ z h ∧ ∃ p, s p ∧ adj p h

noncomputable def rank (l : List H) (adj : P → H → Prop) (z : H → Prop) (s : P → Prop) :=
  count l (live adj z s)

private theorem submod (l : List H) (adj : P → H → Prop)
    (z y : H → Prop) (sub : ∀ h, y h → z h) (c s : P → Prop) :
    rank l adj z (join c s) + rank l adj y (meet c s) ≤
      rank l adj z c + rank l adj y s := by
  induction l with
  | nil => simp [rank, count]
  | cons h hs ih =>
    have step : one (live adj z (join c s) h) + one (live adj y (meet c s) h) ≤
        one (live adj z c h) + one (live adj y s h) := by
      have either : live adj z (join c s) h → live adj z c h ∨ live adj y s h := by
        rintro ⟨hz,p,hp,edge⟩
        rcases hp with hc | hs'
        · exact .inl ⟨hz,p,hc,edge⟩
        · exact .inr ⟨fun a => hz (sub h a),p,hs',edge⟩
      have right : live adj y (meet c s) h → live adj y s h := by
        rintro ⟨hy,p,hp,edge⟩
        exact ⟨hy,p,hp.2,edge⟩
      have both : live adj z (join c s) h → live adj y (meet c s) h → live adj z c h := by
        rintro ⟨hz,_⟩ ⟨_,p,hp,edge⟩
        exact ⟨hz,p,hp.1,edge⟩
      by_cases u : live adj z (join c s) h
      · by_cases v : live adj y (meet c s) h
        · simp [one, u, v, both u v, right v]
        · rcases either u with a | a <;> simp [one, u, v, a]
      · by_cases v : live adj y (meet c s) h
        · simp [one, u, v, right v]
        · simp [one, u, v]
    simp only [rank, count, List.map_cons, List.sum_cons] at ih ⊢
    omega

private theorem restore (l : List H) (adj : P → H → Prop) (s : P → Prop)
    (z y : H → Prop) (sub : ∀ h, y h → z h) :
    rank l adj (fun _ => False) s ≤ rank l adj y s + count l z := by
  induction l with
  | nil => simp [rank, count]
  | cons h hs ih =>
    have step : one (live adj (fun _ => False) s h) ≤ one (live adj y s h) + one (z h) := by
      have alt : live adj (fun _ => False) s h → live adj y s h ∨ z h := by
        rintro ⟨_,e⟩
        by_cases hz : z h
        · exact .inr hz
        · exact .inl ⟨fun a => hz (sub h a),e⟩
      by_cases a : live adj (fun _ => False) s h
      · rcases alt a with e | e <;> simp [one, a, e]
      · simp [one, a]
    simp only [rank, count, List.map_cons, List.sum_cons] at ih ⊢
    omega

private theorem maximum (R : Nat → Prop) (base : R 0) (b : Nat) :
    ∃ i, R i ∧ ∀ j, j ≤ b → R j → j ≤ i := by
  induction b with
  | zero => exact ⟨0,base,fun _ h _ => h⟩
  | succ b ih =>
    by_cases h : R (b+1)
    · exact ⟨b+1,h,fun _ le _ => le⟩
    obtain ⟨i,ok,best⟩ := ih
    refine ⟨i,ok,fun j hj r => best j ?_ r⟩
    have : j ≠ b + 1 := fun e => h (e ▸ r)
    omega

/-- Every failure witnessed by a small set S whose members other than p
    are matched into the undeleted holes places p in one small set C.
    The witness, the deletion and the partial matching can all vary. -/
theorem uniform_exception (ps : List P) (hs : List H) (adj : P → H → Prop)
    (cap : Nat) (z : H → Prop) (room : 64 * count hs z ≤ cap)
    (expands : ∀ s, count ps s ≤ cap →
      33 * count ps s ≤ 32 * rank hs adj (fun _ => False) s) :
    ∃ c : P → Prop, count ps c ≤ 32 * count hs z ∧
    ∀ y : H → Prop, (∀ h, y h → z h) →
    ∀ (p : P) (s : P → Prop), count ps s ≤ cap →
      rank hs adj y s < count ps s →
      (∀ t : P → Prop, (∀ i, t i → s i) → ¬ t p → count ps t ≤ rank hs adj y t) →
      c p := by
  let R (i : Nat) := ∃ c, count ps c ≤ cap ∧ i + rank hs adj z c = count ps c
  have base : R 0 := by
    refine ⟨fun _ => False, ?_, ?_⟩
    · simp [count, one, zeros]
    · simp [rank, count, one, live, zeros]
  obtain ⟨i,⟨c,hc,eq⟩,best⟩ := maximum R base cap
  have hc' : count ps c ≤ 32 * count hs z := by
    have := expands c hc
    have := restore hs adj c z z (fun _ a => a)
    omega
  refine ⟨c,hc',?_⟩
  intro y sub p s hs' bad matched
  apply Classical.byContradiction
  intro out
  have small : count ps s ≤ 32 * count hs z := by
    have := expands s hs'
    have := restore hs adj s z y sub
    omega
  have good := matched (meet c s) (fun _ h => h.2) (fun h => out h.1)
  have := submod hs adj z y sub c s
  have := balance ps c s
  let j := count ps (join c s) - rank hs adj z (join c s)
  have jle : j ≤ cap := by unfold j; omega
  have higher : i < j := by unfold j; omega
  have hj : R j := ⟨join c s, by omega, by unfold j; omega⟩
  exact (Nat.not_lt_of_ge (best j jle hj)) higher

#print axioms uniform_exception
end ArityCheck
