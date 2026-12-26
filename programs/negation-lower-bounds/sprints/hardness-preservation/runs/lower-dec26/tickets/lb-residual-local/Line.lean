import Std.Tactic

/- Finite Hales–Jewett and the obstruction for omitted positions. -/
namespace LocalLine

variable {A B C I J : Type}

def Small (A : Type) : Prop := ∃ xs : List A, ∀ a, a ∈ xs

theorem smallFin (n : Nat) : Small (Fin n) :=
  ⟨List.ofFn (fun i : Fin n => i), fun i => List.mem_ofFn.mpr ⟨i, rfl⟩⟩

theorem smallSum (h : Small I) (k : Small J) : Small (Sum I J) := by
  obtain ⟨xs, hx⟩ := h
  obtain ⟨ys, hy⟩ := k
  refine ⟨xs.map Sum.inl ++ ys.map Sum.inr, ?_⟩
  intro u
  cases u with
  | inl i => exact List.mem_append.mpr (.inl (List.mem_map.mpr ⟨i, hx i, rfl⟩))
  | inr j => exact List.mem_append.mpr (.inr (List.mem_map.mpr ⟨j, hy j, rfl⟩))

theorem smallArrow (h : Small A) (k : Small B) : Small (A → B) := by
  classical
  obtain ⟨xs, hx⟩ := h
  obtain ⟨ys, hy⟩ := k
  by_cases e : Nonempty (A → B)
  · obtain ⟨f₀⟩ := e
    have cover (l : List A) : ∃ fs : List (A → B), ∀ f : A → B,
        ∃ g ∈ fs, ∀ a ∈ l, g a = f a := by
      induction l with
      | nil => exact ⟨[f₀], fun _ => ⟨f₀, by simp, by simp⟩⟩
      | cons a l ih =>
        obtain ⟨fs, hs⟩ := ih
        let set := fun (g : A → B) (b : B) (x : A) => if x = a then b else g x
        refine ⟨fs.flatMap (fun g => ys.map (set g)), fun f => ?_⟩
        obtain ⟨g, hg, eq⟩ := hs f
        refine ⟨set g (f a), List.mem_flatMap.mpr
          ⟨g, hg, List.mem_map.mpr ⟨f a, hy _, rfl⟩⟩, ?_⟩
        intro b hb
        by_cases p : b = a
        · simp [set, p]
        · simp [set, p, eq b ((List.mem_cons.mp hb).resolve_left p)]
    obtain ⟨fs, hs⟩ := cover xs
    refine ⟨fs, fun f => ?_⟩
    obtain ⟨g, hg, eq⟩ := hs f
    exact (show g = f from funext (fun x => eq x (hx x))) ▸ hg
  · exact ⟨[], fun f => (e ⟨f⟩).elim⟩

theorem repeatColor (l : List C) (f : Nat → C) (hf : ∀ i, f i ∈ l) :
    ∃ i j, i < j ∧ j ≤ l.length ∧ f i = f j := by
  classical
  induction l using WellFounded.induction (measure (List.length (α := C))).wf
      generalizing f with
  | h l ih =>
    have p := hf 0
    have pos : 0 < l.length := by cases l <;> simp_all
    by_cases u : ∃ j, 0 < j ∧ j ≤ l.length ∧ f 0 = f j
    · obtain ⟨j, hj⟩ := u
      exact ⟨0, j, hj⟩
    let g := fun i : Nat => f (1 + min i (l.length - 1))
    have good (i : Nat) : g i ∈ l.erase (f 0) := by
      have ne : g i ≠ f 0 := fun e =>
        u ⟨1 + min i (l.length - 1), by omega, by omega, e.symm⟩
      exact (List.mem_erase_of_ne ne).mpr (hf _)
    have len := List.length_erase_of_mem p
    obtain ⟨i, j, ij, hj, he⟩ :=
      ih (l.erase (f 0)) (show (l.erase (f 0)).length < l.length by omega) g good
    refine ⟨1+i,1+j,by omega,by omega,?_⟩
    simpa only [g, Nat.min_eq_left (show i ≤ l.length-1 by omega),
      Nat.min_eq_left (show j ≤ l.length-1 by omega)] using he

def Line (L : A → I → A) : Prop :=
  (∃ i, ∀ x, L x i = x) ∧
    ∀ i, (∀ x, L x i = x) ∨ ∃ a, ∀ x, L x i = a

/-- Initial segments give a pair of endpoints with equal color. -/
theorem pairLine (a b : A) (hc : Small C) :
    ∃ I : Type, Small I ∧ ∀ f : (I → A) → C, ∃ L, Line L ∧ f (L a) = f (L b) := by
  obtain ⟨cs, hs⟩ := hc
  refine ⟨Fin cs.length, smallFin _, fun f => ?_⟩
  let v := fun (i : Nat) (x : Fin cs.length) => if x.val < i then b else a
  obtain ⟨i,j,hij,hj,h⟩ := repeatColor cs (fun i => f (v i)) (fun _ => hs _)
  let L := fun (c : A) (x : Fin cs.length) =>
    if x.val < i then b else if x.val < j then c else a
  refine ⟨L, ⟨⟨⟨i, by omega⟩, fun c => by simp [L,hij]⟩, ?_⟩, ?_⟩
  · intro x
    by_cases xi : x.val < i
    · exact .inr ⟨b, by simp [L,xi]⟩
    by_cases xj : x.val < j
    · exact .inl (by simp [L,xi,xj])
    · exact .inr ⟨a, by simp [L,xi,xj]⟩
  · have la : L a = v i := by funext x; simp [L,v]
    have lb : L b = v j := by
      funext x
      by_cases xi : x.val < i
      · simp [L,v,xi, Nat.lt_trans xi hij]
      · simp [L,v,xi]
    rw [la, lb]
    exact h

def Space (xs : List I) (E : (I → A) → J → A) : Prop :=
  (∀ i ∈ xs, ∃ j, ∀ w, E w j = w i) ∧
  ∀ j, (∃ a, ∀ w, E w j = a) ∨ ∃ i, ∀ w, E w j = w i

/-- All changes from a to b on any subset of the variables are invisible. -/
theorem insensitive (a b : A) (ha : Small A) (xs : List I) (hc : Small C) :
    ∃ J : Type, Small J ∧ ∀ f : (J → A) → C, ∃ E, Space xs E ∧
      ∀ w v, (∀ i, w i = v i ∨ (w i = a ∧ v i = b)) → f (E w) = f (E v) := by
  induction xs generalizing C with
  | nil =>
    refine ⟨Empty, ⟨[],fun x => nomatch x⟩, fun f =>
      ⟨(fun _ e => nomatch e), ⟨by simp,fun e => nomatch e⟩,fun _ _ _ => rfl⟩⟩
  | cons i xs ih =>
    obtain ⟨J,hj,tail⟩ := ih (smallArrow ha hc)
    obtain ⟨K,hk,pair⟩ := pairLine a b (smallArrow (smallArrow hj ha) hc)
    refine ⟨Sum J K,smallSum hj hk,fun f => ?_⟩
    let F := fun (v : K → A) (u : J → A) => f (Sum.elim u v)
    obtain ⟨L,hl,eq⟩ := pair F
    obtain ⟨E,he,stable⟩ := tail (fun u x => F (L x) u)
    refine ⟨fun w => Sum.elim (E w) (L (w i)),⟨?_,?_⟩,?_⟩
    · intro x h
      rcases List.mem_cons.mp h with h|h
      · obtain ⟨k,hk'⟩ := hl.1
        subst x
        exact ⟨.inr k, fun w => hk' (w i)⟩
      · obtain ⟨j,hj'⟩ := he.1 x h
        exact ⟨.inl j,hj'⟩
    · intro x
      cases x with
      | inl j => exact he.2 j
      | inr k =>
        rcases hl.2 k with h|⟨c,h⟩
        · exact .inr ⟨i,fun w => h (w i)⟩
        · exact .inl ⟨c,fun w => h (w i)⟩
    · intro w v h
      change F (L (w i)) (E w) = F (L (v i)) (E v)
      apply Eq.trans (congrFun (stable w v h) (w i))
      rcases h i with e|⟨ew,ev⟩
      · rw [e]
      · rw [ew,ev,eq]

theorem hjList (ha : Small A) (hc : Small C) (xs : List A) :
    ∃ I : Type, Small I ∧ ∀ f : (I → A) → C, ∃ L, Line L ∧
        ∀ a ∈ xs, ∀ b ∈ xs, f (L a) = f (L b) := by
  have simple (ys : List A) (h : ∀ a ∈ ys, ∀ b ∈ ys, a = b) :
      ∃ I : Type, Small I ∧ ∀ f : (I → A) → C, ∃ L, Line L ∧
        ∀ a ∈ ys, ∀ b ∈ ys, f (L a) = f (L b) := by
    exact ⟨Unit, ⟨[()], by simp⟩, fun f =>
      ⟨fun a _ => a, ⟨⟨(),fun _ => rfl⟩, fun _ => .inl (fun _ => rfl)⟩,
       fun a h₁ b h₂ => by rw [h a h₁ b h₂]⟩⟩
  induction xs with
  | nil => exact simple [] (by simp)
  | cons a xs ih =>
    cases xs with
    | nil => exact simple [a] (by simp)
    | cons b ys =>
      obtain ⟨I,⟨is,hi⟩,smaller⟩ := ih
      obtain ⟨J,hj,sp⟩ := insensitive a b ha is hc
      refine ⟨J,hj,fun f => ?_⟩
      obtain ⟨E,he,stable⟩ := sp f
      obtain ⟨L,hl,mono⟩ := smaller (fun w => f (E w))
      refine ⟨fun x => E (L x), ⟨?_,?_⟩,?_⟩
      · obtain ⟨i,h⟩ := hl.1
        obtain ⟨j,u⟩ := he.1 i (hi i)
        exact ⟨j,fun x => (u (L x)).trans (h x)⟩
      · intro j
        rcases he.2 j with ⟨c,h⟩|⟨i,h⟩
        · exact .inr ⟨c,fun x => h (L x)⟩
        rcases hl.2 i with u|⟨c,u⟩
        · exact .inl (fun x => (h (L x)).trans (u x))
        · exact .inr ⟨c,fun x => (h (L x)).trans (u x)⟩
      · have all (x : A) (hx : x ∈ a :: b :: ys) : f (E (L x)) = f (E (L b)) := by
          rcases List.mem_cons.mp hx with e|h
          · subst x
            apply stable
            intro i
            rcases hl.2 i with u|⟨c,u⟩
            · exact .inr ⟨u a,u b⟩
            · exact .inl ((u a).trans (u b).symm)
          · exact mono x h b (by simp)
        exact fun x hx y hy => (all x hx).trans (all y hy).symm

theorem halesJewett (ha : Small A) (hc : Small C) :
    ∃ I : Type, Small I ∧ ∀ f : (I → A) → C, ∃ L, Line L ∧
      ∀ a b, f (L a) = f (L b) := by
  obtain ⟨xs,hx⟩ := ha
  obtain ⟨I,hi,p⟩ := hjList (A := A) ⟨xs,hx⟩ hc xs
  refine ⟨I,hi,fun f => ?_⟩
  obtain ⟨L,h,m⟩ := p f
  exact ⟨L,h,fun a b => m a (hx a) b (hx b)⟩

#print axioms halesJewett


/-- A filled row is none. A row missing its entry in column a is some a.
    Test a cannot see the difference between these two possibilities. -/
def ignores (F : (I → Option A) → A → Bool) :=
  ∀ (a : A) (w v : I → Option A),
    (∀ i, w i = v i ∨ (w i = none ∧ v i = some a)) → F w a = F v a

def win (w : I → Option A) := ∃ i, w i = none

theorem simultaneous (a₀ : A) (ha : Small A) :
    ∃ I : Type, Small I ∧ ∀ F : (I → Option A) → A → Bool, ignores F →
      ∃ w v, win w ∧ ¬ win v ∧ F w = F v := by
  classical
  have hb : Small Bool := ⟨[false,true],fun x => by cases x <;> simp⟩
  obtain ⟨I,hi,hj⟩ := halesJewett ha (smallArrow ha hb)
  refine ⟨I,hi,fun F blind => ?_⟩
  let encode := fun (v : I → A) (i : I) => some (v i)
  obtain ⟨L,hl,mono⟩ := hj (fun v => F (encode v))
  let W := fun i => if ∀ x, L x i = x then none else some (L a₀ i)
  refine ⟨W, encode (L a₀), ?_, ?_, ?_⟩
  · obtain ⟨i,h⟩ := hl.1
    exact ⟨i, by simp [W,h]⟩
  · rintro ⟨i,h⟩
    simp [encode] at h
  · funext a
    refine Eq.trans (blind a W (encode (L a)) ?_) (congrFun (mono a a₀) a)
    intro i
    by_cases var : ∀ x, L x i = x
    · exact .inr (by simp [W,encode,var])
    · obtain ⟨c,h⟩ := (hl.2 i).resolve_left var
      exact .inl (by simp only [W,encode,if_neg var,h])

theorem impossible (a₀ : A) (ha : Small A) :
    ∃ I : Type, Small I ∧ ∀ F : (I → Option A) → A → Bool, ignores F →
      ∀ decode : (A → Bool) → Bool, ¬ ∀ w, (decode (F w) = true ↔ win w) := by
  obtain ⟨I,hi,h⟩ := simultaneous a₀ ha
  refine ⟨I,hi,fun F blind decode exactOn => ?_⟩
  obtain ⟨w,v,yes,no,e⟩ := h F blind
  have p := (exactOn w).mpr yes
  rw [e] at p
  exact no ((exactOn v).mp p)

#print axioms simultaneous
#print axioms impossible

end LocalLine
