import Line

/- Line.lean at the pinned local result proves finite Hales–Jewett.
   Here replacing a full row can increase the designated observer. -/
namespace FullOrder
open LocalLine
variable {A I : Type}

def ordered (F : (I → Option A) → A → Bool) :=
  ∀ (a : A) (w v : I → Option A) (i : I), w i = none → v i = some a →
    (∀ j, j ≠ i → w j = v j) → F w a = true → F v a = true

theorem batch (F : (I → Option A) → A → Bool) (good : ordered F) (a : A)
    (xs : List I) (w v : I → Option A)
    (eq : ∀ i, w i = v i ∨ (i ∈ xs ∧ w i = none ∧ v i = some a)) :
    F w a = true → F v a = true := by
  classical
  induction xs generalizing w with
  | nil =>
    have same : w = v := funext (fun i => (eq i).resolve_right (by simp))
    rw [same]; exact id
  | cons i xs ih =>
    let u (j : I) := if j = i then v i else w j
    have step : F w a = true → F u a = true := by
      rcases eq i with same | ⟨_,hw,hv⟩
      · have e : w = u := by
          funext j; by_cases h : j = i <;> simp [u,h,same]
        rw [e]; exact id
      exact good a w u i hw (by simp [u,hv]) (fun j ne => by simp [u,ne])
    apply fun h => ih u ?_ (step h)
    intro j
    by_cases e : j = i
    · exact Or.inl (by simp [u,e])
    rcases eq j with same | ⟨mem,hw,hv⟩
    · exact Or.inl (by simp [u,e,same])
    exact Or.inr ⟨(List.mem_cons.mp mem).resolve_left e,by simp [u,e,hw],hv⟩

def leBits (x y : A → Bool) := ∀ a, x a = true → y a = true

theorem simultaneous (a₀ : A) (ha : Small A) :
    ∃ I : Type, Small I ∧ ∀ F : (I → Option A) → A → Bool, ordered F →
      ∃ w v, win w ∧ ¬ win v ∧ leBits (F w) (F v) := by
  classical
  have hb : Small Bool := ⟨[false,true],fun x => by cases x <;> simp⟩
  obtain ⟨I,hi,hj⟩ := halesJewett ha (smallArrow ha hb)
  refine ⟨I,hi,fun F good => ?_⟩
  obtain ⟨xs,cover⟩ := hi
  let enc := fun (v : I → A) (i : I) => some (v i)
  obtain ⟨L,hl,mono⟩ := hj (fun v => F (enc v))
  let W := fun i => if ∀ x, L x i = x then none else some (L a₀ i)
  refine ⟨W, enc (L a₀), ?_, ?_, ?_⟩
  · obtain ⟨i,h⟩ := hl.1
    exact ⟨i, by simp [W,h]⟩
  · rintro ⟨i,h⟩; simp [enc] at h
  intro a
  have same : F (enc (L a)) = F (enc (L a₀)) := mono a a₀
  rw [← same]
  apply batch F good a xs
  intro i
  by_cases var : ∀ x, L x i = x
  · exact Or.inr ⟨cover i,by simp [W,var],by simp [enc,var]⟩
  obtain ⟨c,h⟩ := (hl.2 i).resolve_left var
  exact Or.inl (by simp only [W,enc,if_neg var,h])

theorem impossible (a₀ : A) (ha : Small A) :
    ∃ I : Type, Small I ∧ ∀ F : (I → Option A) → A → Bool, ordered F →
      ∀ decode : (A → Bool) → Bool,
        (∀ x y, leBits x y → decode x = true → decode y = true) →
        ¬ ∀ w, (decode (F w) = true ↔ win w) := by
  obtain ⟨I,hi,h⟩ := simultaneous a₀ ha
  refine ⟨I,hi,fun F good decode mono exactOn => ?_⟩
  obtain ⟨w,v,yes,no,le⟩ := h F good
  exact no ((exactOn v).mp (mono _ _ le ((exactOn w).mpr yes)))

#print axioms batch
#print axioms simultaneous
#print axioms impossible
end FullOrder
